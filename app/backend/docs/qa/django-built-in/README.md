# Django Built-in Testing

Django built-in tests are run through `manage.py test` and use Django's test runner.

## How To Run

Run all Django tests:

```bash
uv run python manage.py test
```

Run one app:

```bash
uv run python manage.py test accounts
```

Run one test module/class/method:

```bash
uv run python manage.py test accounts.tests
uv run python manage.py test accounts.tests.MyTestCase
uv run python manage.py test accounts.tests.MyTestCase.test_example
```

## How To Develop

1. Add tests to app-level `tests.py` or a dedicated test package.
2. Use `django.test.TestCase` when DB access and transaction rollback are needed.
3. Use `django.test.SimpleTestCase` for pure logic that does not need the DB.
4. Use fixtures/factories to keep setup readable and deterministic.
5. Keep each test focused on one behavior.

## Example Structure

- `accounts/tests.py`
- `tests/unit/`
- `tests/integrations/`

## Tips

- Name tests clearly using `test_<behavior>`.
- Prefer asserting externally visible behavior, not internal implementation details.
- Keep test data minimal and explicit.
