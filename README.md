# Campus Facility Fault Reporting and Maintenance Management System - CFFRMMS

CFFRMMS is a campus maintenance portal for reporting facility faults, assigning maintenance work, and tracking each request through completion. It is a responsive Progressive Web App (PWA) backed by Django and PostgreSQL.

## Project team

The provided `docs/RAD.md` identifies the project development team as a stakeholder group, but does not list individual group member names. Add the team members’ names here when available.

## Features

- Student and Teacher registration, sign-in, and private report tracking.
- Fault reports with a generated reference, facility and category, optional safety details and photos, and a status history.
- Maintenance Manager report queue with status, category, priority, and overdue filters; assignment creates status history and notifications.
- Maintenance Staff task list and progress updates through `Assigned` → `In Progress` → `Completed`. A repair description is required to complete a task.
- Administrator tools for user accounts and roles, fault categories, and campus facilities.
- Installable PWA manifest and icons, an offline page, cached app assets, and a warning that blocks form submissions while offline.
- Role-based access enforced on the server.

## Technology and architecture

- **Backend and business logic:** Python, Django views, forms, and services
- **Presentation:** Django Templates, HTML5, CSS3, Vanilla JavaScript, and Bootstrap 5
- **Database:** PostgreSQL using Psycopg 3
- **Image handling:** Pillow
- **Configuration:** `python-dotenv` and a local `.env` file
- **Architecture:** Presentation, business logic, and data layers

## Requirements

- Python 3.13 or later
- PostgreSQL with a database named `campus_fault_db`
- Git

## Local setup (Windows PowerShell)

1. Create and activate a virtual environment, then install dependencies:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

2. Create a root-level `.env` file (it is ignored by Git):

   ```dotenv
   SECRET_KEY=replace-with-a-long-random-secret-key
   POSTGRES_PASSWORD=paste-your-local-postgres-password-here
   ```

   Paste your local PostgreSQL `postgres` user password after `POSTGRES_PASSWORD=`. Keep the file private. Generate a new secret key, for example, with:

   ```powershell
   python -c "import secrets; print(secrets.token_urlsafe(50))"
   ```

3. Create the local PostgreSQL database if it does not already exist:

   ```sql
   CREATE DATABASE campus_fault_db;
   ```

   Django is configured to connect as `postgres` at `localhost:5432`.

4. Apply the included migrations, load sample facilities, categories, and accounts, then check the project:

   ```powershell
   python manage.py migrate
   python manage.py seed_data
   python manage.py check
   ```

5. Start the development server and open <http://127.0.0.1:8000/>:

   ```powershell
   python manage.py runserver
   ```

The PWA service worker and install prompt work on localhost during development. The web server and PostgreSQL must be running for report submission, assignment, and status updates. Offline mode provides the cached shell/offline page; it does not queue maintenance changes for later submission.

## Development test accounts

`seed_data` creates one account for each role. All five accounts use the same development password: **`Campus2026!`**.

| Role | Email |
|---|---|
| Student | `student@example.com` |
| Teacher | `teacher@example.com` |
| Maintenance Staff | `staff@example.com` |
| Maintenance Manager | `manager@example.com` |
| Administrator | `admin@example.com` |

These are sample development credentials. Change or remove them before deploying the application outside a local development environment.

## Repository safety

`.gitignore` excludes `venv/`, `.venv/`, `.env`, `__pycache__/`, compiled Python files (`*.pyc`, `*.pyo`, and `*.pyd`), and uploaded `media/` files. Never commit `.env` or real passwords.
