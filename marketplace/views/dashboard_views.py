from django.views.generic import TemplateView

from accounts.mixins import CustomerRequiredMixin, ProviderRequiredMixin


# The mixin comes FIRST so its role check runs before the view's own logic
class CustomerDashboardView(CustomerRequiredMixin, TemplateView):
    template_name = "marketplace/customer_dashboard.html"


class ProviderDashboardView(ProviderRequiredMixin, TemplateView):
    template_name = "marketplace/provider_dashboard.html"