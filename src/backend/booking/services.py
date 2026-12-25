"""Booking service: three levels of protection against double booking.

Level 1  Redis hold (SET NX EX 300): early, clear answer for the second patient.
Level 2  Row lock (SELECT ... FOR UPDATE on the doctor row): serializes confirmations and
         prevents deadlocks between simultaneous INSERTs that check the constraint.
Level 3  PostgreSQL exclusion constraint: final guarantee, always on.
"""
import uuid
from datetime import timedelta

import redis
from django.conf import settings
from django.db import IntegrityError, OperationalError, transaction
from psycopg2.extras import DateTimeTZRange

from booking.models import Appointment
from catalog.models import Doctor

_redis = None

# Delete the hold only if it still belongs to the caller (compare and delete in one step).
_RELEASE_SCRIPT = """
if redis.call('get', KEYS[1]) == ARGV[1] then
    return redis.call('del', KEYS[1])
end
return 0
"""


def get_redis():
    global _redis
    if _redis is None:
        _redis = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)
    return _redis


class SlotTaken(Exception):
    """The slot is held or booked by someone else (HTTP 409)."""


class HoldRequired(Exception):
    """The patient has no valid hold for this slot (HTTP 409)."""


# PostgreSQL or Redis cannot serve the request now, a deadlock included (HTTP 503).
UNAVAILABLE_ERRORS = (OperationalError, redis.ConnectionError, redis.TimeoutError)


def _key(doctor_id, start):
    return f"hold:{doctor_id}:{start.isoformat()}"


def _time_range(doctor, start):
    return DateTimeTZRange(start, start + timedelta(minutes=doctor.slot_minutes))


def hold_slot(doctor_id, start, patient_id):
    """Level 1. Returns a hold id or raises SlotTaken."""
    hold_id = f"{patient_id}:{uuid.uuid4().hex}"
    ok = get_redis().set(_key(doctor_id, start), hold_id, nx=True, ex=settings.HOLD_TTL_SECONDS)
    if not ok:
        raise SlotTaken()
    # Only the one request that got the hold reaches the database. The check comes after SET:
    # a booking releases its hold after the commit, so a booked slot is always visible here.
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
        booked = Appointment.objects.filter(
            doctor=doctor, status__in=Appointment.ACTIVE, time_range__overlap=_time_range(doctor, start)
        ).exists()
        if booked:
            raise SlotTaken()
    except Exception:
        release_hold(doctor_id, start, hold_id)
        raise
    return hold_id


def release_hold(doctor_id, start, hold_id):
    """Removes the hold if it belongs to hold_id; a hold of another patient stays."""
    get_redis().eval(_RELEASE_SCRIPT, 1, _key(doctor_id, start), hold_id)


def confirm_booking(doctor_id, start, patient_id, hold_id=None):
    """Levels 2 and 3 (and the check of level 1). Returns the appointment or raises SlotTaken."""
    protection = settings.BOOKING_PROTECTION
    if protection["hold"]:
        if not hold_id or get_redis().get(_key(doctor_id, start)) != hold_id:
            raise HoldRequired()
    doctor = Doctor.objects.get(pk=doctor_id)
    try:
        with transaction.atomic():
            if protection["lock"]:
                Doctor.objects.select_for_update().get(pk=doctor_id)  # level 2
            appointment = Appointment.objects.create(  # level 3 checks on INSERT
                doctor=doctor,
                patient_id=patient_id,
                time_range=_time_range(doctor, start),
            )
    except IntegrityError:
        if protection["hold"]:
            release_hold(doctor_id, start, hold_id)
        raise SlotTaken()
    if protection["hold"]:
        release_hold(doctor_id, start, hold_id)
    return appointment


def cancel_appointment(appointment_id):
    updated = Appointment.objects.filter(pk=appointment_id, status=Appointment.BOOKED).update(
        status=Appointment.CANCELLED
    )
    return bool(updated)
