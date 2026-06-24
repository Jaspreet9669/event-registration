# Event Registration System

A Django REST API for managing events and user registrations, with an admin panel for organizers.

## Features

- **Events** — list and view event details (title, description, location, dates, capacity)
- **Registrations** — authenticated users can register, view, and cancel their registrations
- **Capacity tracking** — spots remaining and full-event validation
- **Authentication** — token-based API auth (register + login)
- **Admin panel** — Django admin for organizers to manage events and registrations

## Quick Start

```powershell
cd C:\Users\sidhu\Projects\event-registration
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py seed_events
python manage.py runserver
```

Admin panel: http://127.0.0.1:8000/admin/ (login: `admin` / `admin123`)

API base: http://127.0.0.1:8000/api/

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | No | Create a user account |
| POST | `/api/auth/login/` | No | Get auth token |
| GET | `/api/events/` | No | List active events |
| GET | `/api/events/{id}/` | No | Event details |
| POST | `/api/events/{id}/register/` | Yes | Register for an event |
| GET | `/api/registrations/` | Yes | List your registrations |
| GET | `/api/registrations/{id}/` | Yes | Registration detail |
| POST | `/api/registrations/{id}/cancel/` | Yes | Cancel a registration |

## Example Usage

**Register a user:**

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"jane","email":"jane@example.com","password":"securepass123"}'
```

**Login (returns token):**

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"jane","password":"securepass123"}'
```

**List events:**

```bash
curl http://127.0.0.1:8000/api/events/
```

**Register for event #1:**

```bash
curl -X POST http://127.0.0.1:8000/api/events/1/register/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"notes":"Vegetarian meal please"}'
```

**View your registrations:**

```bash
curl http://127.0.0.1:8000/api/registrations/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

**Cancel registration #1:**

```bash
curl -X POST http://127.0.0.1:8000/api/registrations/1/cancel/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

## PostgreSQL

Set these in `.env` to use PostgreSQL instead of SQLite:

```
DB_ENGINE=postgresql
DB_NAME=event_registration
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

Then run `python manage.py migrate`.

## Project Structure

```
event-registration/
├── config/          # Django project settings
├── events/          # Events app (models, views, serializers)
├── manage.py
└── requirements.txt
```
