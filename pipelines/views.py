"""Views for the pipelines dashboard and detail pages."""

from __future__ import annotations

from django.contrib import messages
from django.db.models import Count
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Pipeline, PipelineRun
from .tasks import run_pipeline


def dashboard(request: HttpRequest) -> HttpResponse:
    """
    Display a high‑level overview of all pipelines and recent activity.

    The page shows:
    * A list of pipelines with basic metadata
    * The most recent runs across all pipelines
    * Simple KPI counts (total pipelines, runs, successes, failures)
    """
    pipelines = Pipeline.objects.all()
    recent_runs = PipelineRun.objects.select_related("pipeline")[:10]

    kpis = {
        "pipelines_total": pipelines.count(),
        "runs_total": PipelineRun.objects.count(),
        "runs_success": PipelineRun.objects.filter(status=PipelineRun.STATUS_SUCCESS).count(),
        "runs_failed": PipelineRun.objects.filter(status=PipelineRun.STATUS_FAILED).count(),
    }

    context = {
        "pipelines": pipelines,
        "recent_runs": recent_runs,
        "kpis": kpis,
    }
    return render(request, "pipelines/dashboard.html", context)


def pipeline_detail(request: HttpRequest, pk: int) -> HttpResponse:
    """
    Show a single pipeline with its historical runs.

    Users can also trigger a retry from this page via a POST request.
    """
    pipeline = get_object_or_404(Pipeline, pk=pk)
    runs = pipeline.runs.all()

    context = {
        "pipeline": pipeline,
        "runs": runs,
    }
    return render(request, "pipelines/detail.html", context)


def trigger_run(request: HttpRequest, pk: int) -> HttpResponse:
    """
    Endpoint to trigger a new pipeline run synchronously.

    The user is redirected back to the pipeline detail page with a flash
    message indicating the outcome of the run.
    """
    pipeline = get_object_or_404(Pipeline, pk=pk)

    if request.method != "POST":
        # For convenience we still allow GET in case someone hits the URL
        # directly, but the HTML UI uses a POST form.
        return redirect("pipelines:pipeline_detail", pk=pipeline.pk)

    run = run_pipeline(pipeline)

    if run.status == PipelineRun.STATUS_SUCCESS:
        messages.success(
            request,
            f"Pipeline '{pipeline.name}' completed successfully "
            f"with {run.records_processed} records processed.",
        )
    else:
        messages.error(
            request,
            f"Pipeline '{pipeline.name}' failed. Error: {run.error_message or 'Unknown error.'}",
        )

    return redirect("pipelines:pipeline_detail", pk=pipeline.pk)

