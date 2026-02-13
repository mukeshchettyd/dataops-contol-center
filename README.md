# DataOps Control Center - Pipeline Monitoring Dashboard

This repository contains **dataops_dashboard**, a minimal Django 4+ project with a `pipelines` app
that provides a simple **DataOps Control Center** for monitoring ETL pipelines and their runs.

The dashboard is intentionally lightweight and synchronous (no Celery/Redis) so it is easy to run
locally and extend.

## Features

- **MySQL-backed Django project** configured via environment variables (`.env` / `env.example`)
- **Models**: `Pipeline` and `PipelineRun` to track ETL jobs, status, metrics, and errors
- **Admin**: full CRUD for both models
- **Dashboard view** with:
  - KPI cards (pipelines, total runs, successes, failures)
  - pipelines list
  - recent runs table with colored status badges
- **Pipeline detail view**:
  - pipeline metadata and last-run status
  - run history table
  - "Run Pipeline" button that triggers a synchronous ETL simulation
- **Task runner** (`pipelines/tasks.py`) that:
  - simulates ETL work with sleeps
  - randomly succeeds or fails
  - records `records_processed`, status, and error message
  - logs to `logs/pipelines.log`
- **Bootstrap-based UI** with a small custom CSS/JS layer

## Prerequisites

- Python 3.10+ (recommended)
- MySQL server accessible from your machine
- A virtual environment tool such as `venv` or `pipenv`

## Setup

1. **Clone the repository** (if you have not already)

   ```bash
   git clone <your-repo-url>
   cd dataops-contol-center
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows PowerShell
   # source .venv/bin/activate  # On Linux/macOS
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Copy the example file and edit values as needed:

   ```bash
   copy .env.example .env  # On Windows
   # cp .env.example .env  # On Linux/macOS
   ```

   Update `.env` with your MySQL connection details:

   - `DB_NAME`
   - `DB_USER`
   - `DB_PASSWORD`
   - `DB_HOST`
   - `DB_PORT`

5. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

6. **Create a superuser for the Django admin**

   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**

   ```bash
   python manage.py runserver
   ```

8. **Create pipelines and monitor runs**

   - Navigate to the Django admin: `http://127.0.0.1:8000/admin/`
   - Log in with the superuser you created
   - Create one or more `Pipeline` records
   - Visit the dashboard: `http://127.0.0.1:8000/`
   - Click into a pipeline detail page and use the **Run Pipeline** button to trigger runs

## Notes

- The project uses **MySQL** as the default database via `django.db.backends.mysql`.
- The `dataops_dashboard/__init__.py` module tries to install **PyMySQL** as a drop-in
  replacement for `MySQLdb`. On Windows this is often easier than building `mysqlclient`.
- All ETL executions are **synchronous** for now. If you later add Celery or another
  task runner, you can reuse the logic in `pipelines/tasks.py` as a starting point.

