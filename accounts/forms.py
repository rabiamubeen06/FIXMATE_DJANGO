from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User
from .validators import PROFILE_MAX_MB, check_image


class UserFieldsCleanMixin:
    """Shared cleaning for phone number and profile picture."""

    def clean_phone_number(self):
        # phone_number is unique + nullable: save empty input as NULL, never ""
        return self.cleaned_data.get("phone_number") or None

    def clean_profile_picture(self):
        picture = self.cleaned_data.get("profile_picture")
        if picture:
            picture = check_image(picture, PROFILE_MAX_MB)
        return picture

    def _mark_picture_for_preview(self):
        self.fields["profile_picture"].widget.attrs["data-preview"] = "true"


class RegisterForm(UserFieldsCleanMixin, UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "phone_number", "role", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._mark_picture_for_preview()


class LoginForm(AuthenticationForm):
    """Django's AuthenticationForm checks username/password via authenticate()."""


class ProfileForm(UserFieldsCleanMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone_number", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._mark_picture_for_preview()