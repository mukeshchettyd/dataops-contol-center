"""
Simple task runner utilities for ETL pipeline simulations.

These functions are intentionally synchronous (no Celery or background worker)
so they are easy to understand and run locally. A task run will:

* Mark the associated PipelineRun as RUNNING
* Sleep briefly to simulate work
* Randomly succeed or fail
* Store records processed and optional error message
* Log progress to the ``pipelines`` logger
"""

from __future__ import annotations

import logging
import random
import time

from django.utils import timezone

from .models import Pipeline, PipelineRun

logger = logging.getLogger("pipelines")


def run_pipeline(pipeline: Pipeline) -> PipelineRun:
    """
    Execute a synchronous simulation of an ETL pipeline.

    A new ``PipelineRun`` record is created and updated as the task progresses.
    """
    run = PipelineRun.objects.create(pipeline=pipeline, status=PipelineRun.STATUS_RUNNING)
    logger.info("Starting ETL pipeline '%s' (run id=%s)", pipeline.code, run.id)

    try:
        # Simulate work with a few small steps so logs and timestamps change.
        total_steps = 3
        records_processed = 0

        for step in range(1, total_steps + 1):
            logger.info("Pipeline '%s' step %s/%s running…", pipeline.code, step, total_steps)
            # Sleep a little to simulate IO / processing.
            time.sleep(0.7)
            # Randomly add some processed records.
            records_processed += random.randint(50, 250)

        # Randomly decide if this run succeeds or fails.
        if random.random() < 0.8:
            # 80% chance of success
            run.status = PipelineRun.STATUS_SUCCESS
            run.error_message = ""
            logger.info(
                "Pipeline '%s' completed successfully (records_processed=%s)",
                pipeline.code,
                records_processed,
            )
        else:
            # 20% chance of failure
            run.status = PipelineRun.STATUS_FAILED
            run.error_message = "Simulated ETL failure (random error)."
            logger.warning(
                "Pipeline '%s' failed during execution (run id=%s)",
                pipeline.code,
                run.id,
            )

        run.records_processed = records_processed
    except Exception as exc:  # pragma: no cover - defensive
        # Capture unexpected errors and mark the run as failed.
        run.status = PipelineRun.STATUS_FAILED
        run.error_message = f"Unexpected error: {exc!r}"
        logger.exception("Unexpected error while running pipeline '%s'", pipeline.code)
    finally:
        run.finished_at = timezone.now()
        run.save(update_fields=["status", "records_processed", "error_message", "finished_at"])

    return run

