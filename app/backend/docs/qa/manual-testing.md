# Manual Testing Guide (Current App State)

This guide reflects the current implementation status in the backend as of 2026-07-24.

## Preconditions

1. Dependencies installed.
2. Database migrated.
3. Local dev server running.

Example startup commands:

```bash
uv run python manage.py migrate
uv run python manage.py runserver
```

## What Is Currently Wired

Based on current URL configuration, only the admin route is registered:

- `/admin/` is configured in `config/urls.py`.

The following templates and auth flows exist in files, but are not currently wired in root URL patterns:

- Home template (`templates/home.html`)
- Sign-up template (`templates/registration/signup.html`)
- Login/logout/password reset templates in `templates/registration/`
- Accounts URL config (`accounts/urls.py`) is not included in `config/urls.py`

## Manual Test Cases

### 1) Server Smoke Test

Steps:

1. Start the Django server.
2. Open `http://127.0.0.1:8000/`.

Expected current result:

- Likely `404 Not Found` because root (`/`) route is not defined.

### 2) Admin Route

Steps:

1. Open `http://127.0.0.1:8000/admin/`.
2. Verify admin login page renders.

Expected current result:

- Admin login page loads successfully.

### 3) Signup Route Discovery

Steps:

1. Open `http://127.0.0.1:8000/signup/`.

Expected current result:

- Likely `404 Not Found` because `accounts/urls.py` is not included in root URLs.

### 4) Auth Route Discovery

Steps:

1. Open `http://127.0.0.1:8000/accounts/login/`.
2. Open `http://127.0.0.1:8000/accounts/logout/`.

Expected current result:

- Likely `404 Not Found` unless auth URL patterns are explicitly included.

### 5) Template Rendering Check (Developer Validation)

Steps:

1. Confirm templates exist under `templates/` and `templates/registration/`.
2. Confirm links/forms in templates match intended route names.

Expected current result:

- Templates are present, but route wiring is incomplete.

## Suggested Next State To Enable Full Manual QA

1. Add route for home page in `config/urls.py`.
2. Include `accounts.urls` in `config/urls.py`.
3. Include Django auth URLs (`django.contrib.auth.urls`) in `config/urls.py`.
4. Verify `accounts/urls.py` points to an implemented sign-up view callable.
5. Re-run this manual guide and update expected results from 404 to success paths.
