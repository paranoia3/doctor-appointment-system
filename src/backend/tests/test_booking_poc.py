"""Automated tests of the booking proof of concept (PA2 component F; requirements FR-5, FR-6, NFR-1)."""
import threading
from datetime import timedelta

import pytest
import redis
from django.db import IntegrityError, OperationalError, connection, transaction
from psycopg2.extras import DateTimeTZRange
from rest_framework.test import APIClient

from booking import services
from booking.models import Appointment
from tests.conftest import START

pytestmark = pytest.mark.django_db(transaction=True)


def _hold(client, doctor, patient):
    return client.post("/api/v1/slots/hold", {"doctor_id": doctor.pk, "start": START.isoformat(), "patient_id": patient}, format="json")


def _confirm(client, doctor, patient, hold_id=None):
    return client.post(
        "/api/v1/appointments",
        {"doctor_id": doctor.pk, "start": START.isoformat(), "patient_id": patient, "hold_id": hold_id},
        format="json",
    )


def test_hold_then_confirm_creates_one_booked_appointment(doctor):
    c = APIClient()
    hold = _hold(c, doctor, 1)
    assert hold.status_code == 201
    resp = _confirm(c, doctor, 1, hold.data["hold_id"])
    assert resp.status_code == 201 and resp.data["status"] == "booked"
    assert Appointment.objects.filter(doctor=doctor, status="booked").count() == 1


def test_second_patient_cannot_hold_a_held_slot(doctor):
    c = APIClient()
    assert _hold(c, doctor, 1).status_code == 201
    assert _hold(c, doctor, 2).status_code == 409


def test_confirm_without_valid_hold_is_rejected(doctor):
    c = APIClient()
    assert _confirm(c, doctor, 1, "forged-hold").status_code == 409
    assert Appointment.objects.count() == 0


def test_exclusion_constraint_rejects_overlapping_appointment(doctor):
    Appointment.objects.create(doctor=doctor, patient_id=1, time_range=DateTimeTZRange(START, START + timedelta(minutes=20)))
    overlap = DateTimeTZRange(START + timedelta(minutes=10), START + timedelta(minutes=30))
    with pytest.raises(IntegrityError), transaction.atomic():
        Appointment.objects.create(doctor=doctor, patient_id=2, time_range=overlap)


def test_cancelled_slot_can_be_booked_again(doctor, protection):
    protection(hold=False)
    first = services.confirm_booking(doctor.pk, START, 1)
    assert services.cancel_appointment(first.pk)
    second = services.confirm_booking(doctor.pk, START, 2)
    assert second.patient_id == 2


def _simultaneous(doctor, n=100, use_hold=True):
    """n patients try to book one slot at the same time; returns the list of status codes."""
    barrier, codes = threading.Barrier(n), []

    def worker(patient):
        client = APIClient()
        barrier.wait()
        try:
            hold_id = None
            if use_hold:
                r = _hold(client, doctor, patient)
                if r.status_code != 201:
                    codes.append(r.status_code)
                    return
                hold_id = r.data["hold_id"]
            codes.append(_confirm(client, doctor, patient, hold_id).status_code)
        finally:
            connection.close()

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    return codes


@pytest.mark.parametrize("hold,lock", [(True, True), (False, True), (True, False)])
def test_100_simultaneous_requests_give_exactly_one_appointment(doctor, protection, hold, lock):
    protection(hold=hold, lock=lock)
    codes = _simultaneous(doctor, use_hold=hold)
    assert Appointment.objects.filter(doctor=doctor, status="booked").count() == 1
    assert codes.count(201) == 1
    assert codes.count(409) == 99
    assert services.get_redis().keys("hold:*") == []


def test_constraint_alone_gives_one_appointment_but_may_deadlock(doctor, protection):
    """Without hold and lock PostgreSQL may report deadlocks (HTTP 503), never a double booking.

    20 requests, not 100: each deadlock is resolved only after deadlock_timeout (1 s).
    """
    protection(hold=False, lock=False)
    codes = _simultaneous(doctor, n=20, use_hold=False)
    assert Appointment.objects.filter(doctor=doctor, status="booked").count() == 1
    assert codes.count(201) == 1
    assert codes.count(409) + codes.count(503) == 19


def test_booked_slot_cannot_be_held(doctor):
    c = APIClient()
    hold = _hold(c, doctor, 1)
    assert _confirm(c, doctor, 1, hold.data["hold_id"]).status_code == 201
    assert _hold(c, doctor, 2).status_code == 409
    assert services.get_redis().keys("hold:*") == []


def test_failed_confirmation_releases_the_hold(doctor):
    c = APIClient()
    hold = _hold(c, doctor, 1)
    Appointment.objects.create(doctor=doctor, patient_id=2, time_range=DateTimeTZRange(START, START + timedelta(minutes=20)))
    assert _confirm(c, doctor, 1, hold.data["hold_id"]).status_code == 409
    assert services.get_redis().keys("hold:*") == []


def test_hold_of_another_patient_is_not_released(doctor):
    hold_id = services.hold_slot(doctor.pk, START, 1)
    services.release_hold(doctor.pk, START, "2:other")
    assert services.get_redis().get(services._key(doctor.pk, START)) == hold_id


def _raise(error):
    def fail(*args, **kwargs):
        raise error
    return fail


def test_database_failure_gives_503(doctor, protection, monkeypatch):
    protection(hold=False)
    monkeypatch.setattr(Appointment.objects, "create", _raise(OperationalError("deadlock detected")))
    assert _confirm(APIClient(), doctor, 1).status_code == 503


def test_redis_failure_gives_503(doctor, monkeypatch):
    monkeypatch.setattr(services.get_redis(), "set", _raise(redis.ConnectionError("down")))
    assert _hold(APIClient(), doctor, 1).status_code == 503


def test_unknown_doctor_gives_404_and_no_hold(db):
    r = APIClient().post("/api/v1/slots/hold", {"doctor_id": 999999, "start": START.isoformat(), "patient_id": 1}, format="json")
    assert r.status_code == 404
    assert services.get_redis().keys("hold:*") == []


@pytest.mark.parametrize("body", [{}, {"doctor_id": "x", "start": START.isoformat(), "patient_id": 1}, {"doctor_id": 1, "start": "2027-01-12T09:00:00", "patient_id": 1}])
def test_invalid_request_gives_400(body):
    assert APIClient().post("/api/v1/slots/hold", body, format="json").status_code == 400


def test_hold_expires_after_five_minutes(doctor):
    c = APIClient()
    assert _hold(c, doctor, 1).status_code == 201
    ttl = services.get_redis().ttl(services._key(doctor.pk, START))
    assert 295 <= ttl <= 300
