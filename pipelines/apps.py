from django.apps import AppConfig


class PipelinesConfig(AppConfig):
    """Configuration for the pipelines app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "pipelines"
    verbose_name = "Data Pipelines"

