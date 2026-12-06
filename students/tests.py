from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from students.models import Student
from teachers.models import Teacher


class SchoolManagerPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_superuser(
            username="test-admin",
            email="admin@isepat.edu.sn",
            password="Test-Only-Password-2026!",
        )

    def setUp(self):
        self.client.force_login(self.user)

    def test_homepage_renders_school_information_and_navigation(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["school_name"], "Ya Seynabou School")
        self.assertContains(response, "Ya Seynabou School")
        self.assertContains(response, "504 étudiants")
        self.assertContains(response, "dont")
        self.assertContains(response, "Étudiants")

    def test_student_list_renders_students_and_status(self):
        response = self.client.get(reverse("student_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "504 étudiants")
        self.assertContains(response, "DIOP")
        self.assertContains(response, "Inactif")

    def test_student_detail_renders_contact_information(self):
        response = self.client.get(reverse("student_detail", args=[1]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Awa")
        self.assertContains(response, "77 123 45 67")
        self.assertContains(response, '<a href="/students/" class="active">Étudiants</a>')
        self.assertContains(response, "/static/students/style.css")

    def test_missing_student_returns_404(self):
        response = self.client.get(reverse("student_detail", args=[9999]))

        self.assertEqual(response.status_code, 404)

    def test_class_filter_only_shows_matching_students(self):
        response = self.client.get(reverse("students_by_class", args=["L1"]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Awa")
        self.assertContains(response, "Fatou")
        self.assertTrue(
            all(student.classe == "L1" for student in response.context["students"])
        )

    def test_empty_class_shows_empty_state(self):
        response = self.client.get(reverse("students_by_class", args=["M1"]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Aucun étudiant inscrit.")

    def test_teacher_and_about_pages_render(self):
        teachers_response = self.client.get(reverse("teacher_list"))
        about_response = self.client.get(reverse("about"))

        self.assertEqual(teachers_response.status_code, 200)
        self.assertContains(teachers_response, "42 enseignants")
        self.assertContains(teachers_response, "Mathématiques")
        self.assertEqual(about_response.status_code, 200)
        self.assertContains(about_response, "À propos")

    def test_student_duplicate_email_is_rejected(self):
        response = self.client.post(
            reverse("students:create"),
            {
                "first_name": "Aminata",
                "last_name": "Faye",
                "email": "AWA.DIOP@ECOLE.SN",
                "classe": "L1",
                "phone": "",
                "active": "on",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "existe déjà")

    def test_student_email_is_case_insensitively_unique_in_database(self):
        Student.objects.create(
            first_name="Case",
            last_name="Test",
            email="case.test@example.sn",
            classe="L1",
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Student.objects.create(
                    first_name="Case",
                    last_name="Duplicate",
                    email="CASE.TEST@EXAMPLE.SN",
                    classe="L1",
                )

    def test_student_phone_is_normalized_and_validated(self):
        invalid = self.client.post(
            reverse("students:create"),
            {
                "first_name": "Test",
                "last_name": "Invalide",
                "email": "test.invalide@ecole.sn",
                "classe": "L1",
                "phone": "77-12",
            },
        )
        self.assertContains(invalid, "9 chiffres")

        valid = self.client.post(
            reverse("students:create"),
            {
                "first_name": "Aminata",
                "last_name": "Faye",
                "email": "aminata.faye@ecole.sn",
                "classe": "L1",
                "phone": "77 123 45 67",
                "active": "on",
            },
        )
        student = Student.objects.get(email="aminata.faye@ecole.sn")
        self.assertRedirects(valid, reverse("students:detail", args=[student.id]))
        self.assertEqual(student.phone, "771234567")

    def test_student_update_and_delete(self):
        student = Student.objects.create(
            first_name="Test",
            last_name="Update",
            email="test.update@ecole.sn",
            classe="L1",
        )

        update = self.client.post(
            reverse("students:update", args=[student.id]),
            {
                "first_name": "Test",
                "last_name": "Update",
                "email": "test.update@ecole.sn",
                "classe": "L2",
                "phone": "",
                "active": "on",
            },
        )
        self.assertRedirects(update, reverse("students:detail", args=[student.id]))
        student.refresh_from_db()
        self.assertEqual(student.classe, "L2")

        confirmation = self.client.get(
            reverse("students:delete", args=[student.id])
        )
        self.assertContains(confirmation, "Supprimer")

        deletion = self.client.post(
            reverse("students:delete", args=[student.id])
        )
        self.assertRedirects(deletion, reverse("students:list"))
        self.assertFalse(Student.objects.filter(id=student.id).exists())

    def test_teacher_create(self):
        response = self.client.post(
            reverse("teachers:create"),
            {
                "first_name": "Moussa",
                "last_name": "Ndiaye",
                "email": "moussa.ndiaye@isepat.edu.sn",
                "subject": "Mathématiques",
            },
        )

        teacher = Teacher.objects.get(email="moussa.ndiaye@isepat.edu.sn")
        self.assertRedirects(response, reverse("teachers:list"))
        self.assertEqual(teacher.subject, "Mathématiques")
