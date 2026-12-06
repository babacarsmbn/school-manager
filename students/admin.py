from django.contrib import admin

from .models import Grade, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "last_name", "first_name", "classe", "email", "phone", "active",
    )
    list_filter = ("classe", "active")
    search_fields = ("last_name", "first_name", "email")


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "term", "score")
    list_filter = ("term", "subject")
    search_fields = ("student__first_name", "student__last_name", "subject")
