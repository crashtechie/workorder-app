# QA Testing Guide

This folder organizes testing guidance by test type used in this backend.

## Test Types

- [Security](security/README.md)
- [Django Built-in](django-built-in/README.md)
- [Unit](unit/README.md)
- [Integrations](integrations/README.md)
- [End-to-End](end-to-end/README.md)

## Manual Testing

- [Current App State Manual Testing Guide](manual-testing.md)

## Quick Start

Run all pytest-based tests:

```bash
uv run pytest
```

Run Django built-in tests:

```bash
uv run python manage.py test
```

Run security scan:

```bash
uv run bandit -c pyproject.toml -r .
```

Run end-to-end tests (Playwright-marked):

```bash
uv run pytest -m playwright -q
```

If `uv` is not available in your environment, use your active virtual environment and run the same commands without `uv run`.
