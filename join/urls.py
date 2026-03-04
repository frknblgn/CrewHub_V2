from django.urls import path

from . import views

urlpatterns = [
    path("", views.join_team, name="join_team"),
]
