from io import BytesIO
from tempfile import TemporaryDirectory

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.test import override_settings
from django.contrib.auth import get_user_model
from django.urls import reverse
from PIL import Image

from pages.models import GalleryImage
from students.models import Grade, Student


class GalleryAndGradesTests(TestCase):
    def test_uploaded_image_is_displayed_in_gallery(self):
        image_buffer = BytesIO()
        Image.new("RGB", (1, 1), color="blue").save(image_buffer, format="PNG")
        uploaded_image = SimpleUploadedFile(
            "school.png", image_buffer.getvalue(), content_type="image/png"
        )

        with TemporaryDirectory() as media_root:
            with override_settings(MEDIA_ROOT=media_root):
                image = GalleryImage.objects.create(
                    title="Notre école",
                    alt_text="Bâtiment principal",
                    image=uploaded_image,
                )
                response = self.client.get(reverse("pages:gallery"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Galerie de l'école")
        self.assertContains(response, "Notre école")
        self.assertContains(response, "Bâtiment principal")
        self.assertContains(response, image.image.url)

    def test_gallery_shows_school_photos_and_admin_upload_link(self):
        admin_user = get_user_model().objects.create_superuser(
            username="gallery-admin",
            email="gallery-admin@example.com",
            password="test-password",
        )
        self.client.force_login(admin_user)

        response = self.client.get(reverse("pages:gallery"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "students/gallery/jean-mermoz.jpg")
        self.assertContains(response, "students/gallery/jacques-majorelle.jpg")
        self.assertContains(response, "students/gallery/salles-de-cours-modernes.jpg")
        self.assertContains(response, reverse("admin:pages_galleryimage_add"))

        upload_page = self.client.get(reverse("admin:pages_galleryimage_add"))
        self.assertEqual(upload_page.status_code, 200)

    def test_gallery_hides_restricted_navigation_for_unprivileged_user(self):
        user = get_user_model().objects.create_user(
            username="student-no-permissions",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("pages:gallery"))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, f'href="{reverse("students:list")}"')
        self.assertNotContains(response, f'href="{reverse("teachers:list")}"')
        self.assertNotContains(response, reverse("admin:pages_galleryimage_add"))

    def test_student_sees_only_grades_matching_their_username_email(self):
        student = Student.objects.create(
            first_name="Awa",
            last_name="Diop",
            email="awa.diop@example.sn",
            classe="L1",
        )
        other_student = Student.objects.create(
            first_name="Moussa",
            last_name="Fall",
            email="moussa.fall@example.sn",
            classe="L1",
        )
        Grade.objects.create(
            student=student, subject="Mathématiques", term="T1", score="16.50"
        )
        Grade.objects.create(
            student=other_student, subject="Physique", term="T1", score="18.00"
        )
        user = get_user_model().objects.create_user(
            username=student.email,
            email=student.email,
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("pages:my_grades"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mathématiques")
        self.assertContains(response, "16,50")
        self.assertNotContains(response, "Physique")
        self.assertNotContains(response, "18.00")

    def test_grade_page_requires_login(self):
        response = self.client.get(reverse("pages:my_grades"))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('pages:my_grades')}",
        )

    def test_account_without_matching_student_gets_no_grade_records(self):
        user = get_user_model().objects.create_user(
            username="staff-account",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("pages:my_grades"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Aucune fiche étudiant ne correspond")
