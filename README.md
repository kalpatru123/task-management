# Task Management

A small full-stack Django task management app with SQLite, Django templates, static CSS, admin support, and CRUD screens.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Features

- Create, edit, and delete tasks
- Track priority, due date, and completion status
- Filter by open, completed, or all tasks
- Manage tasks through the Django admin
