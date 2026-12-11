from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, UpdateView

from .forms import LoginForm, ProfileForm, RegisterForm
from .models import RoleStatus, User


def dashboard_url_for(user):
    """Where each kind of user lands after login. Staff is decided by is_staff, not role.
    Only URL *names* are used, so accounts never imports from marketplace."""
    if user.is_staff:
        return reverse("admin:index")  # becomes staff_stats in Phase 4
    if user.role == RoleStatus.PROVIDER:
        return reverse("provider_dashboard")
    return reverse("customer_dashboard")


class RegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = "accounts/register.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:  # already logged in: skip the form
            return redirect(dashboard_url_for(request.user))
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        self.object = form.save()  # UserCreationForm hashes the password
        login(self.request, self.object)  # log the new user in immediately
        messages.success(self.request, "Welcome to FixMate! Your account is ready.")
        return redirect(dashboard_url_for(self.object))


class UserLoginView(LoginView):
    authentication_form = LoginForm
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    def get_default_redirect_url(self):
        # used when there is no ?next= in the URL
        return dashboard_url_for(self.request.user)


class ProfileView(LoginRequiredMixin, UpdateView):
    form_class = ProfileForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        return self.request.user  # users can only ever edit themselves

    def form_valid(self, form):
        messages.success(self.request, "Profile updated.")
        return super().form_valid(form)