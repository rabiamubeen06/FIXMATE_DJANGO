
from django.db.models import Q

from ..models import Booking


def bookings_for_user(user):
    """Only the bookings this person takes part in (as customer or as provider).
    Views fetch through this, so someone else's booking is a 404."""
    return (
        Booking.objects.filter(
            Q(offer__service_request__customer=user) | Q(offer__service_provider__user=user)
        )
        .select_related(
            "offer__service_request__category",
            "offer__service_request__customer",
            "offer__service_provider__user",
        )
    )