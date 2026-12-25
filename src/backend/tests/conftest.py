from datetime import datetime, timezone

import pytest
from django.conf import settings

from booking import services
from catalog.models import Doctor

START = datetime(2027, 1, 12, 9, 0, tzinfo=timezone.utc)


@pytest.fixture(autouse=True)
def clean_redis():
    services.get_redis().flushdb()
    yield
    services.get_redis().flushdb()


@pytest.fixture
def doctor(db):
    return Doctor.objects.create(name="Dr. Test", slot_minutes=20)


@pytest.fixture
def protection():
    """Switch protection levels for one test, restore afterwards."""
    old = dict(settings.BOOKING_PROTECTION)

    def set_levels(hold=True, lock=True):
        settings.BOOKING_PROTECTION = {"hold": hold, "lock": lock}

    yield set_levels
    settings.BOOKING_PROTECTION = old
