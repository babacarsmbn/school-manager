from django.db import models
from django.db.models.functions import Lower
from django.core.validators import MaxValueValidator, MinValueValidator


class Student(models.Model):
    first_name = models.CharField("prénom", max_length=100)
    last_name = models.CharField("nom", max_length=100)
    email = models.EmailField("email", unique=True)
    phone = models.CharField("téléphone", max_length=20, blank=True, default="")
    classe = models.CharField("classe", max_length=10)
    active = models.BooleanField("actif", default=True)
    birth_date = models.DateField("date de naissance", null=True, blank=True)
    created_at = models.DateTimeField("inscrit le", auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]
        constraints = [
            models.UniqueConstraint(
                Lower("email"),
                name="unique_student_email_case_insensitive",
            ),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def clean(self):
        super().clean()
        self.email = self.email.strip().lower()


class Grade(models.Model):
    TERMS = [
        ("T1", "Trimestre 1"),
        ("T2", "Trimestre 2"),
        ("T3", "Trimestre 3"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="étudiant",
    )
    subject = models.CharField("matière", max_length=100)
    term = models.CharField("trimestre", max_length=2, choices=TERMS)
    score = models.DecimalField(
        "note sur 20",
        max_digits=4,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
    )

    class Meta:
        ordering = ["term", "subject"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "subject", "term"],
                name="unique_student_subject_term_grade",
            ),
        ]

    def __str__(self):
        return f"{self.student} — {self.subject} ({self.get_term_display()})"
