# Local Setup

Use these steps to get the backend ready for development.

## Prerequisites

- Python 3.14+
- `uv` installed locally, or a containerized environment based on the backend `Dockerfile`

## Install Dependencies

From `app/backend`:

```bash
uv sync
```

If you are using a local interpreter instead of `uv`, install the project dependencies from `pyproject.toml`.

## Initialize the Database

Apply migrations before first run or after schema changes:

```bash
uv run python manage.py migrate
```

Create an admin user if you need access to Django admin:

```bash
uv run python manage.py createsuperuser
```

## Start the Development Server

```bash
uv run python manage.py runserver
```

To bind to a specific host or port:

```bash
uv run python manage.py runserver 0.0.0.0:8000
```

The app uses SQLite in the current backend settings, so no separate database service is required for local development.

## Windows Note

This workspace currently has a Linux-style virtual environment checked in under `.venv`, so do not rely on `app/backend/.venv/bin/python` directly on Windows. Use `uv run` or recreate the environment with a Windows Python interpreter if you want a native Windows venv.