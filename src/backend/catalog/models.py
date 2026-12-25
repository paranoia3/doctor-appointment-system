from django.db import models


class Doctor(models.Model):
    """DOCTOR entity of the data model (reduced to the fields the PoC needs)."""
    name = models.CharField(max_length=120)
    slot_minutes = models.PositiveSmallIntegerField(default=20)
