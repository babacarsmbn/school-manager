from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import GalleryImage
from students.models import Grade, Student


@login_required
def home(request):
    context = {
        "school_name": "Ya Seynabou School",
        "nb_students": Student.objects.count(),
        "nb_active": Student.objects.filter(active=True).count(),
    }
    return render(request, "pages/home.html", context)


def about(request):
    return render(request, "pages/about.html")


def gallery(request):
    return render(
        request,
        "pages/gallery.html",
        {"gallery_images": GalleryImage.objects.all()},
    )


@login_required
def my_grades(request):
    student = Student.objects.filter(
        email__iexact=request.user.get_username()
    ).first()
    grades = Grade.objects.filter(student=student) if student else Grade.objects.none()
    return render(
        request,
        "pages/my_grades.html",
        {"student": student, "grades": grades},
    )
