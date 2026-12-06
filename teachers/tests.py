from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Teacher


class TeacherManagementTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_superuser(
            username="teacher-admin",
            email="admin@example.sn",
            password="test-password",
        )
        self.client.force_login(user)

    def test_create_rejects_email_outside_school_domain(self):
        response = self.client.post(
            reverse("teachers:create"),
            {
                "first_name": "Aminata",
                "last_name": "Faye",
                "email": "aminata@example.com",
                "subject": "Mathématiques",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Le domaine autorisé est @isepat.edu.sn")
        self.assertFalse(Teacher.objects.filter(email="aminata@example.com").exists())

    def test_update_and_delete_teacher(self):
        teacher = Teacher.objects.create(
            first_name="Moussa",
            last_name="Ndiaye",
            email="moussa@isepat.edu.sn",
            subject="Mathématiques",
        )

        update = self.client.post(
            reverse("teachers:update", args=[teacher.id]),
            {
                "first_name": "Moussa",
                "last_name": "Ndiaye",
                "email": "moussa@isepat.edu.sn",
                "subject": "Physique",
            },
        )
        self.assertRedirects(update, reverse("teachers:list"))
        teacher.refresh_from_db()
        self.assertEqual(teacher.subject, "Physique")

        confirmation = self.client.get(
            reverse("teachers:delete", args=[teacher.id])
        )
        self.assertEqual(confirmation.status_code, 200)
        self.assertTrue(Teacher.objects.filter(pk=teacher.id).exists())

        deletion = self.client.post(
            reverse("teachers:delete", args=[teacher.id])
        )
        self.assertRedirects(deletion, reverse("teachers:list"))
        self.assertFalse(Teacher.objects.filter(pk=teacher.id).exists())
