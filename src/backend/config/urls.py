from django.urls import path
from booking.views import HoldSlotView, AppointmentView

urlpatterns = [
    path("api/v1/slots/hold", HoldSlotView.as_view()),
    path("api/v1/appointments", AppointmentView.as_view()),
]
