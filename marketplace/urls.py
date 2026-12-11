from django.urls import path

from .views import dashboard_views, request_views

urlpatterns = [
    # dashboards
    path("customer/dashboard/", dashboard_views.CustomerDashboardView.as_view(), name="customer_dashboard"),
    path("provider/dashboard/", dashboard_views.ProviderDashboardView.as_view(), name="provider_dashboard"),
    # customer requests
    path("customer/requests/new/", request_views.RequestCreateView.as_view(), name="request_create"),
    path("customer/requests/", request_views.MyRequestsListView.as_view(), name="my_requests"),
    path("customer/requests/<int:pk>/", request_views.RequestDetailView.as_view(), name="request_detail"),
]