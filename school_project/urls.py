from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

from pages.views import about, home
from students.views import student_detail, student_list, students_by_class
from teachers.views import teacher_list

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("students/", student_list, name="student_list"),
    path("students/classe/<str:classe>/", students_by_class, name="students_by_class"),
    path("students/<int:id>/", student_detail, name="student_detail"),
    path("teachers/", teacher_list, name="teacher_list"),
    path("accounts/", include("accounts.urls")),
    path("", include("pages.urls")),
    path("students/", include("students.urls")),
    path("teachers/", include("teachers.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)