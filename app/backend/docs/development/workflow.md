# Development Workflow

Use this workflow when making backend changes.

## Typical Loop

1. Update code in the Django app or templates.
2. Run the smallest relevant test command.
3. Apply migrations if the schema changed.
4. Re-run the affected tests and verify the app still starts.

## Common Commands

```bash
uv run python manage.py check
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py test
uv run pytest tests/unit -q
uv run pytest tests/integrations -q
uv run black .
uv run bandit -c pyproject.toml -r .
```

## When To Use Which Test

- Use `python manage.py test` for Django-native checks that match project conventions.
- Use `pytest tests/unit -q` for focused logic tests.
- Use `pytest tests/integrations -q` for cross-component behavior.
- Use `bandit` before merge when security-sensitive code changes.

## Migrations

- Keep migrations small and reviewable.
- Commit migrations with the code that depends on them.
- Check generated migration files before applying them to ensure the schema change matches the intended model change.

## Formatting And Static Checks

The backend uses `black` for formatting and `bandit` for security scanning. Run both on touched areas before opening a PR when practical.