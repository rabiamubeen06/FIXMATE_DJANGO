from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("catalog.urls")),      # home, about, categories
    path("", include("accounts.urls")),     # register, login, logout, profile
    path("", include("marketplace.urls")),  # dashboards (more routes in later phases)
]

# Django serves uploaded media only in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)