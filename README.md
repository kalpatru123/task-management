# Task Management

A small full-stack Django task management app with SQLite, Django templates, static CSS, admin support, and CRUD screens.

Live Demo: [Task Management](https://task-management-9fnv.onrender.com/)

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Deploy on Render Free

Create a Render Web Service manually and choose the Free instance type.

```text
Build Command: pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
Start Command: gunicorn config.wsgi:application
```

Environment variables:

```text
DEBUG=False
SECRET_KEY=<a long random secret>
ALLOWED_HOSTS=.onrender.com,localhost,127.0.0.1
```

For a free demo, leave `DATABASE_URL` unset. The app will use SQLite.

## Features

- Create, edit, and delete tasks
- Track priority, due date, and completion status
- Filter by open, completed, or all tasks
- Manage tasks through the Django admin
