
from django.db import IntegrityError, transaction
from django.utils import timezone

from accounts.models import VerificationStatus

from ..models import Booking, BookingStatus, Offer, OfferStatus, RequestStatus, ServiceRequest

# a booking that is still "alive": waiting to happen, or already done
ACTIVE_BOOKING_STATUSES = (BookingStatus.CONFIRMED, BookingStatus.COMPLETED)


class OfferError(Exception):
    """A business rule was broken. The message is safe to show to the user."""


def has_active_booking(service_request):
    """True if the request already has a Confirmed or Completed booking."""
    return Booking.objects.filter(
        offer__service_request=service_request, status__in=ACTIVE_BOOKING_STATUSES
    ).exists()


def check_can_offer(provider, service_request):
    """Raise OfferError unless this provider may bid on this request right now."""
    if provider is None or provider.verification_status != VerificationStatus.APPROVED:
        raise OfferError("Only approved providers can submit offers.")
    if service_request.status != RequestStatus.OPEN:
        raise OfferError("This request is no longer open.")
    if has_active_booking(service_request):
        raise OfferError("This request already has a booking.")
    if Offer.objects.filter(service_request=service_request, service_provider=provider).exists():
        raise OfferError("You have already submitted an offer for this request.")


def submit_offer(provider, service_request, price, arrival_time):
    """Create a Pending offer. Rules: Approved provider, Open request, price > 0,
    future arrival time, one offer per provider per request."""
    if price is None or price <= 0:
        raise OfferError("Price must be greater than zero.")
    if arrival_time is None or arrival_time <= timezone.now():
        raise OfferError("Arrival time must be in the future.")

    with transaction.atomic():
        # re-read the request under a lock so we see its real, current status
        locked = ServiceRequest.objects.select_for_update().get(pk=service_request.pk)
        check_can_offer(provider, locked)
        try:
            return Offer.objects.create(
                service_request=locked, service_provider=provider,
                price=price, arrival_time=arrival_time,
            )
        except IntegrityError:
            # two clicks at the same moment: the DB unique constraint is the last line of defence
            raise OfferError("You have already submitted an offer for this request.")