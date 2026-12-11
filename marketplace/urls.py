from django.urls import path

from .views import dashboard_views

urlpatterns = [
    path("customer/dashboard/", dashboard_views.CustomerDashboardView.as_view(), name="customer_dashboard"),
    path("provider/dashboard/", dashboard_views.ProviderDashboardView.as_view(), name="provider_dashboard"),
]