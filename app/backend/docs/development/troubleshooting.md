# Troubleshooting

## `uv` Is Not Found

Install `uv` locally or use the project container image. If you already have Python installed, you can still run the documented commands through your active environment by omitting `uv run`.

## Django Cannot Start

Check these first:

- The virtual environment is active, or you are running through `uv run`.
- Migrations have been applied.
- `DJANGO_SETTINGS_MODULE` is set to `config.settings`.

## Admin Login Does Not Work

Create a fresh superuser with `uv run python manage.py createsuperuser` and confirm you are using the local SQLite database at `app/backend/db.sqlite3`.

## Windows Virtual Environment Issues

If the checked-in `.venv` does not run on Windows, recreate the environment with a Windows Python interpreter or use `uv run` so the tool resolves the correct environment for your platform.