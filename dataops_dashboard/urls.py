"""Project-level URL configuration for DataOps Control Center."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Pipelines dashboard at the root path
    path("", include("pipelines.urls")),
]

