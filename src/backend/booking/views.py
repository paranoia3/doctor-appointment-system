from django.utils.dateparse import parse_datetime
from rest_framework.response import Response
from rest_framework.views import APIView

from booking import services
from catalog.models import Doctor


def _parse(request):
    """Returns (doctor_id, start, patient_id) or None if the request is not valid."""
    try:
        start = parse_datetime(str(request.data.get("start", "")))
        doctor_id = int(request.data.get("doctor_id"))
        patient_id = int(request.data.get("patient_id"))
    except (TypeError, ValueError):
        return None
    if start is None or start.tzinfo is None:
        return None
    return doctor_id, start, patient_id


class BookingAPIView(APIView):
    """Common validation and error answers of the booking endpoints."""

    def post(self, request):
        parsed = _parse(request)
        if parsed is None:
            return Response({"detail": "doctor_id, start (with time zone) and patient_id are required"}, status=400)
        try:
            return self.handle(request, *parsed)
        except (services.SlotTaken, services.HoldRequired):
            return Response({"detail": self.conflict_text}, status=409)
        except Doctor.DoesNotExist:
            return Response({"detail": "Doctor not found"}, status=404)
        except services.UNAVAILABLE_ERRORS:
            return Response({"detail": "Service is busy, try again"}, status=503)


class HoldSlotView(BookingAPIView):
    conflict_text = "Slot is being booked"

    def handle(self, request, doctor_id, start, patient_id):
        hold_id = services.hold_slot(doctor_id, start, patient_id)
        return Response({"hold_id": hold_id, "expires_in": 300}, status=201)


class AppointmentView(BookingAPIView):
    conflict_text = "Choose another slot"

    def handle(self, request, doctor_id, start, patient_id):
        appointment = services.confirm_booking(doctor_id, start, patient_id, request.data.get("hold_id"))
        return Response({"id": appointment.pk, "status": appointment.status}, status=201)
