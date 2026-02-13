"""Admin registrations for Pipeline and PipelineRun models."""

from django.contrib import admin

from .models import Pipeline, PipelineRun


@admin.register(Pipeline)
class PipelineAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "is_active", "created_at", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "code", "description")
    prepopulated_fields = {"code": ("name",)}


@admin.register(PipelineRun)
class PipelineRunAdmin(admin.ModelAdmin):
    list_display = (
        "pipeline",
        "status",
        "records_processed",
        "started_at",
        "finished_at",
    )
    list_filter = ("status", "pipeline")
    search_fields = ("pipeline__name", "error_message")
    autocomplete_fields = ("pipeline",)

