# End-to-End Testing

End-to-end (E2E) tests validate user-facing workflows across UI, routing, auth, and persistence boundaries.

## How To Run

Install Playwright browsers (first time only):

```bash
uv run playwright install
```

Run E2E tests marked with `playwright`:

```bash
uv run pytest -m playwright -q
```

Run all integration and E2E tests together:

```bash
uv run pytest tests/integrations -q
```

Run one E2E test by node id:

```bash
uv run pytest tests/integrations/test_e2e_example.py::test_login_flow -q
```

## How To Develop

1. Put E2E scenarios in `tests/integrations/` and mark them with `@pytest.mark.playwright`.
2. Keep each test scenario centered on one user journey.
3. Prefer robust selectors and visible text assertions over brittle implementation selectors.
4. Keep setup/teardown explicit so failed runs are easy to debug.
5. Save artifacts (screenshots, traces, videos) only when needed for debugging.

## Example Test Skeleton

```python
import pytest


@pytest.mark.playwright
def test_login_flow(page, live_server):
    page.goto(live_server.url)
    page.get_by_role("button", name="Login").click()
    page.get_by_label("Username").fill("demo")
    page.get_by_label("Password").fill("demo-password")
    page.get_by_role("button", name="Log in").click()
    page.get_by_text("Welcome").is_visible()
```

## CI Suggestions

- Run `pytest -m playwright` in a dedicated job.
- Keep browser installation cached between runs.
- Upload Playwright artifacts for failed test jobs.
