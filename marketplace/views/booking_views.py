from django.shortcuts import get_object_or_404
from django.views.generic import DetailView

from accounts.mixins import CustomerOrProviderRequiredMixin

from ..services.bookings import bookings_for_user


class BookingDetailView(CustomerOrProviderRequiredMixin, DetailView):
    template_name = "marketplace/booking_detail.html"
    context_object_name = "booking"

    def get_object(self, queryset=None):
        # participants only: anyone else gets a 404
        return get_object_or_404(bookings_for_user(self.request.user), pk=self.kwargs["pk"])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        booking = self.object
        context["service_request"] = booking.offer.service_request
        context["is_customer"] = booking.offer.service_request.customer_id == self.request.user.pk
        return context