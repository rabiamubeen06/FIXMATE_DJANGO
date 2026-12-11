from django.test import TestCase
from django.urls import reverse

from accounts.models import User

PW = "Str0ng!pass99"


def reg(c, name, role):
    return c.post(reverse("register"), {
        "username": name, "email": f"{name}@x.com", "password1": PW,
        "password2": PW, "role": role, "phone_number": ""})


class Phase1Smoke(TestCase):
    def test_public_pages(self):
        for n in ["home", "about", "categories", "login", "register"]:
            self.assertEqual(self.client.get(reverse(n)).status_code, 200, n)

    def test_register_redirects_and_empty_phone_is_null(self):
        r1 = reg(self.client, "cust1", "C")
        self.assertRedirects(r1, reverse("customer_dashboard"))
        self.client.post(reverse("logout"))
        r2 = reg(self.client, "prov1", "P")
        self.assertRedirects(r2, reverse("provider_dashboard"))
        self.assertEqual(User.objects.filter(phone_number__isnull=True).count(), 2)

    def test_role_guards(self):
        self.assertEqual(self.client.get(reverse("customer_dashboard")).status_code, 302)
        reg(self.client, "cust1", "C")
        self.assertEqual(self.client.get(reverse("customer_dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("provider_dashboard")).status_code, 403)
        self.assertEqual(self.client.get(reverse("profile")).status_code, 200)

    def test_login_and_bad_login(self):
        reg(self.client, "cust1", "C")
        self.client.post(reverse("logout"))
        ok = self.client.post(reverse("login"), {"username": "cust1", "password": PW})
        self.assertRedirects(ok, reverse("customer_dashboard"))
        self.client.post(reverse("logout"))
        bad = self.client.post(reverse("login"), {"username": "cust1", "password": "x"})
        self.assertEqual(bad.status_code, 200)