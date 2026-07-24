# Backend

## QA Contribution Checklist

Use this checklist before opening a PR.

1. Pick the right test type for your change.
2. Add or update tests for new behavior and edge cases.
3. Run the relevant test commands locally.
4. Run security scanning.
5. Confirm no broad tool exceptions were added without justification.

### Test Guides

- QA index: [docs/qa/README.md](docs/qa/README.md)
- Security tests: [docs/qa/security/README.md](docs/qa/security/README.md)
- Django built-in tests: [docs/qa/django-built-in/README.md](docs/qa/django-built-in/README.md)
- Unit tests: [docs/qa/unit/README.md](docs/qa/unit/README.md)
- Integration tests: [docs/qa/integrations/README.md](docs/qa/integrations/README.md)
- End-to-end tests: [docs/qa/end-to-end/README.md](docs/qa/end-to-end/README.md)
- Manual testing guide: [docs/qa/manual-testing.md](docs/qa/manual-testing.md)

### Common Commands

```bash
uv run pytest
uv run python manage.py test
uv run pytest tests/unit -q
uv run pytest tests/integrations -q
uv run pytest -m playwright -q
uv run bandit -c pyproject.toml -r .
```
