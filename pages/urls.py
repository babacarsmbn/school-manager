from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("galerie/", views.gallery, name="gallery"),
    path("mes-notes/", views.my_grades, name="my_grades"),
]
