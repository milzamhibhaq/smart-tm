# Smart Task Manager

Smart Task Manager is a simple web-based task management application built with Python Flask and SQLite. The application allows users to register, log in, add tasks, mark tasks as completed, and delete tasks. Each user manages their own task list separately.

---

## Features

- User registration and login
- Secure session management
- Add new tasks
- Mark tasks as completed
- Delete tasks
- User-specific dashboard
- SQLite database storage
- REST API endpoint for task retrieval
- Responsive interface with HTML/CSS/JavaScript

---

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- JavaScript

---

## Project Structure

```
smart-task-manager/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   ├── dashboard.html
│   ├── login.html
│   └── register.html
│
├── instance/
│   └── taskmanager.db
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/python-ci.yml
├── app.py
├── requirements.txt
├── requirements-dev.txt
├── setup.cfg
└── README.md
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/milzamhibhaq/smart-tm.git
cd smart-tm
```

2. Install dependencies:

```bash
py -m pip install -r requirements.txt
py -m pip install -r requirements-dev.txt
```

---

## Run the Application

```bash
py app.py
```

Open your browser at:

```
http://127.0.0.1:5000/
```

---

## Usage

- Register a new account using username, email, and password.
- Log in with your email and password.
- Add tasks from the dashboard.
- Mark tasks as completed.
- Delete tasks you no longer need.

---

## Database

The application uses an SQLite database located at `instance/taskmanager.db` to store:

- User accounts
- User tasks
- Task status

---

## Testing and CI

This repository includes a GitHub Actions workflow at `.github/workflows/python-ci.yml` that runs:

- `flake8 --select=E,F .`
- `pytest`
- `coverage report --fail-under=80`

Dev dependencies are defined in `requirements-dev.txt`.

---

## Future Improvements

- Edit task functionality
- Due dates and priority levels
- Password encryption
- Improved responsive design
- Search and filtering

---

## Author

Milzam Hibhaq

