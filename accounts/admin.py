from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import ProviderProfile, User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ("username", "email", "role", "phone_number", "is_staff")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("username", "email", "phone_number")
    # add our extra fields to the built-in user forms
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("FixMate", {"fields": ("role", "phone_number", "profile_picture")}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ("FixMate", {"fields": ("email", "role", "phone_number")}),
    )


@admin.register(ProviderProfile)
class ProviderProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "experience", "verification_status", "created_at")
    list_filter = ("verification_status",)
    search_fields = ("user__username", "user__email")
    filter_horizontal = ("services", "service_areas")