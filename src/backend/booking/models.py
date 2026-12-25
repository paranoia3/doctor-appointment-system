from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeOperators
from django.db import models
from django.db.models import Q


class Appointment(models.Model):
    """APPOINTMENT entity. The exclusion constraint is the last level of protection."""
    BOOKED, CANCELLED = "booked", "cancelled"
    ACTIVE = ("booked", "in_progress")

    doctor = models.ForeignKey("catalog.Doctor", on_delete=models.PROTECT)
    patient_id = models.IntegerField()  # PoC: no patient table, no authentication
    time_range = DateTimeRangeField()
    status = models.CharField(max_length=20, default=BOOKED)

    class Meta:
        constraints = [
            ExclusionConstraint(
                name="no_overlap_per_doctor",
                expressions=[("doctor", RangeOperators.EQUAL), ("time_range", RangeOperators.OVERLAPS)],
                condition=Q(status__in=["booked", "in_progress"]),
            )
        ]
