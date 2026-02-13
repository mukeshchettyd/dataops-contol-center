"""App-level URL configuration for the pipelines dashboard."""

from django.urls import path

from . import views

app_name = "pipelines"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("pipelines/<int:pk>/", views.pipeline_detail, name="pipeline_detail"),
    path("pipelines/<int:pk>/run/", views.trigger_run, name="trigger_run"),
]

