# Workorder App

A Django + React work order management application designed for field technicians and service teams. The app provides both a Django-rendered web interface and a REST API backend, with a React frontend intended for deployment as a mobile app (Android & iOS) that works online or offline.

Licensed under the [GNU Affero General Public License v3.0](app/LICENSE) — © 2026 [Dan Smith](https://github.com/crashtechie).

---

## Overview

- **Field technicians** can view and manage their assigned work orders from a mobile app.
- **Back-office staff** can manage work orders through the Django web interface.
- **Customers** (planned) can check work order status, add comments, or cancel requests.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend framework | Django 6.0+ |
| REST API | Django REST Framework |
| Database (current) | SQLite 3 |
| Database (planned) | Multi-database architecture |
| Frontend (planned) | React |
| Mobile (planned) | React Native (Android & iOS) |
| Python | 3.14+ |

---

## Project Structure

```
workorder-app/
├── app/
│   ├── LICENSE
│   ├── backend/
│   │   ├── manage.py
│   │   ├── pyproject.toml
│   │   ├── db.sqlite3
│   │   ├── accounts/          # User registration & authentication
│   │   ├── config/            # Django project settings & URLs
│   │   ├── static/            # CSS and static assets
│   │   ├── templates/         # HTML templates (base, home, auth)
│   │   └── tests/             # Unit and integration tests
│   └── frontend/              # React frontend (planned)
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Backend Setup

```bash
cd app/backend

# Install dependencies
uv sync
# or: pip install django "django-restframework" uuid

# Apply database migrations
uv run python manage.py migrate

# Create a superuser (optional)
uv run python manage.py createsuperuser

# Start the development server
uv run python manage.py runserver or uv run python manage.py runserver {ip}:{port}
```

The app will be available at `http://127.0.0.1:8000/` or `http://{user defined ip}:{port}`.

> **Note:** `DEBUG = True` and a default `SECRET_KEY` are used in development. Do **not** deploy to production without overriding these via environment variables.

---

## Development Roadmap

> Subject to change at any time.

| Phase | Description | Status |
|---|---|---|
| 1 | Functional Django backend with HTML templates and SQLite | In progress |
| 2 | REST API layer using SQLite | Planned |
| 3 | React frontend integrated with the API | Planned |
| 4 | Multi-database architecture for the backend | Planned |
| 5 | Mobile app (Android & iOS) with offline support for field techs | Planned |
| 6 | Customer portal — view work order status, add comments, cancel | Planned |

---

## License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.  
See [app/LICENSE](app/LICENSE) for the full license text.

All rights reserved by [Dan Smith](https://github.com/crashtechie).