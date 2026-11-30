# To-Do List Web Application

A clean, modern, and beginner-friendly To-Do List web application built using **Django** and **SQLite** for a college assignment.

---

## 🚀 How to Run the Project

### Step 1: Open Terminal and Navigate to the Project Directory
```bash
cd "todo_project"
```

### Step 2: Ensure Dependencies Are Installed
Django must be installed in your Python environment:
```bash
pip install django
```

### Step 3: Apply Migrations (Already configured)
```bash
python3 manage.py migrate
```

### Step 4: Start the Development Server
```bash
python3 manage.py runserver
```

### Step 5: Open in Your Browser
Open your browser and visit:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 📋 Features
- **Add Tasks**: Add new tasks with title and optional description.
- **View All Tasks**: View all tasks in a clean structured table with creation date and status badges.
- **Edit Tasks**: Update the title and description of any existing task.
- **Toggle Completion Status**: Mark tasks as "Completed" (green badge with strikethrough) or revert to "Pending" (orange badge).
- **Delete Tasks**: Safely delete tasks using secure POST requests.
- **Empty State**: Displays a friendly message (`No tasks yet. Add your first task!`) when no tasks exist.
- **Real-Time Summary**: Displays task counters for Total, Completed, and Pending tasks.

---

## 🗂️ Project Structure
```text
todo_project/
│
├── manage.py
├── db.sqlite3
│
├── todo_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── tasks/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── add_task.html
│   └── edit_task.html
│
└── static/
    └── css/
        └── style.css
```

---

## 🧪 Running Automated Tests
To run the automated tests:
```bash
python3 manage.py test
```
All 9 test cases pass successfully.
