from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/actors", views.actors, name="actors"),
    path("api/path", views.find_path, name="find_path"),
]
