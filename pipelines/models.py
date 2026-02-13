"""Database models for ETL pipelines and their runs."""

from __future__ import annotations

from django.db import models


class Pipeline(models.Model):
    """
    Represents a logical ETL pipeline/job.

    This model stores basic metadata about a pipeline. Individual executions
    of the pipeline are tracked via the related ``PipelineRun`` model.
    """

    name = models.CharField(max_length=200, unique=True)
    code = models.SlugField(
        max_length=100,
        unique=True,
        help_text="Short code used to identify the pipeline (e.g. daily_sales_etl).",
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class PipelineRun(models.Model):
    """
    Represents a single execution attempt of a ``Pipeline``.

    The run tracks high‑level metrics that are useful for monitoring, such as
    status, records processed, and an optional error message.
    """

    STATUS_SUCCESS = "SUCCESS"
    STATUS_FAILED = "FAILED"
    STATUS_RUNNING = "RUNNING"

    STATUS_CHOICES = [
        (STATUS_SUCCESS, "Success"),
        (STATUS_FAILED, "Failed"),
        (STATUS_RUNNING, "Running"),
    ]

    pipeline = models.ForeignKey(
        Pipeline,
        on_delete=models.CASCADE,
        related_name="runs",
    )
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default=STATUS_RUNNING,
    )
    records_processed = models.PositiveIntegerField(default=0)
    error_message = models.TextField(blank=True)

    class Meta:
        ordering = ["-started_at"]

    def __str__(self) -> str:
        return f"{self.pipeline.name} run at {self.started_at:%Y-%m-%d %H:%M:%S}"

