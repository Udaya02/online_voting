# VoteSecure — Online Voting Platform

A full-stack online voting web application built with **Django 5.2**, **Python**, **PostgreSQL on Render**, and **vanilla HTML/CSS/JavaScript**.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![Database](https://img.shields.io/badge/Database-PostgreSQL-blue)

## Features

- **Secure Authentication** — Registration with email verification, login/logout
- **Election Management** — Admin can create, edit, schedule, and delete elections
- **Candidate Management** — Add/edit/remove candidates with photos and bios
- **One-Vote Enforcement** — Database-level unique constraint prevents double voting
- **Real-time Results** — Live Chart.js charts with auto-polling every 5 seconds
- **Admin Dashboard** — Stats overview, voter turnout, election management
- **Responsive Design** — Mobile-first dark theme with glassmorphism UI
- **Security** — CSRF protection, parameterized queries (ORM), session security, vote hashing

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.12 + Django 5.2 |
| Hosted database | Render PostgreSQL |
| Local default database | SQLite (unless `DATABASE_URL` is configured) |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Charts | Chart.js 4 |
| Auth | Django built-in + email verification |
| Static files | WhiteNoise |

## Local Setup

### 1. Clone & activate an environment

```bash
git clone https://github.com/Udaya02/online_voting.git
cd online_voting
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

Create a `.env` file with a local secret key:

```env
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
```

The project uses SQLite by default for local development. To use PostgreSQL instead, set `DATABASE_URL` to your PostgreSQL connection string.

### 3. Apply migrations and run

```bash
python manage.py migrate
python manage.py runserver 8080
```

Visit: **http://localhost:8080**

### 4. Create a local administrator

```bash
python manage.py createsuperuser
```

## Hosted Demo

**Live website:** https://votesecure-iajx.onrender.com

The hosted login page displays these shared demo credentials:

| Account | Username | Password |
|---------|----------|----------|
| Admin dashboard | `admin1` | `Admin@123` |
| Voter 1 | `voter1` | `Voter@123` |
| Voter 2 | `voter2` | `Voter2@123` |
| Voter 3 | `voter3` | `Voter3@123` |

These are public demo accounts, not private accounts. Anyone can use the admin account to modify demo elections. All visitors share the same three voter accounts, and each account can cast only one vote per election. Do not enter real personal data or use this application for a real election.

The hosted demo account creation command is `python manage.py create_demo_users`. It reads its usernames and passwords from Render environment variables. The command is not part of the normal web-service startup.

## Project Structure

```
online_voting/
├── accounts/          # User auth app (registration, login, profiles)
├── elections/         # Core app (elections, candidates, voting, results)
├── templates/         # HTML templates
│   ├── accounts/      # Auth pages
│   ├── elections/     # Voter pages
│   └── admin_panel/   # Admin pages
├── static/            # CSS, JS, images
├── online_voting/     # Django project settings
├── manage.py
├── requirements.txt
└── .env               # Local environment config (gitignored)
```

## Render Deployment

The repository includes `render.yaml` for the Render Blueprint configuration. The hosted service:

1. Installs dependencies from `requirements.txt`.
2. Collects static files.
3. Applies database migrations on startup.
4. Runs Django through Gunicorn.
5. Uses Render PostgreSQL through `DATABASE_URL`.

Production must use `DEBUG=False` and a generated `SECRET_KEY`. Configure SMTP environment variables in Render to send real verification emails; the hosted demo currently uses Django's console email backend.
