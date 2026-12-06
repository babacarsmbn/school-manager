from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


class LoginRedirectTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="student@example.sn",
            password="test-password",
        )

    def test_login_returns_to_safe_next_url(self):
        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "student@example.sn",
                "password": "test-password",
                "next": "/mes-notes/",
            },
        )

        self.assertRedirects(response, "/mes-notes/")

    def test_login_ignores_external_next_url(self):
        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "student@example.sn",
                "password": "test-password",
                "next": "https://example.com/",
            },
        )

        self.assertRedirects(response, reverse("pages:home"))
