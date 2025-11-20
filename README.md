# 📝 Internship Notes App

A scalable fullstack web application built with **React.js** and **Flask**, featuring JWT-based authentication, a protected dashboard, and CRUD operations on notes. Designed for internship evaluation with a focus on clean architecture, responsiveness, and API documentation.

---

## 🚀 Features

### ✅ Frontend (React + Bootstrap)
- Responsive UI with Bootstrap 5
- Register/Login forms with validation
- Protected dashboard route
- Notes CRUD (Create, Read, Update, Delete)
- Search and filter notes
- Logout flow with token clearing

### ✅ Backend (Flask + SQLAlchemy)
- JWT-based authentication
- User registration, login, and profile endpoints
- Notes API with full CRUD
- SQLite (or Postgres-ready) database
- Password hashing with bcrypt
- Swagger UI for API docs

---

## 🧱 Tech Stack

| Layer     | Tech                          |
|-----------|-------------------------------|
| Frontend  | React.js, Bootstrap           |
| Backend   | Flask, Flask-RESTX, SQLAlchemy|
| Auth      | JWT, bcrypt                   |
| Docs      | Swagger UI via Flask-RESTX    |
| Database  | SQLite (default)              |

---

##  Folder Structure

/client         → React frontend /server         → Flask backend ├── app/ │   ├── models/ │   ├── routes/ │   ├── utils/ │   └── init.py ├── migrations/ └── run.py

##  API Documentation

Interactive Swagger UI available at:
http://localhost:5000/docs


Includes:
- `/api/auth/register`
- `/api/auth/login`
- `/api/auth/profile`
- `/api/notes/` (GET, POST)
- `/api/notes/<id>` (PUT, DELETE)

---

## 🛠️ Setup Instructions

### 1. Clone the Repo

```bash
git clone https://github.com/your-username/internship-notes-app.git
cd internship-notes-app
---
## Backend Setup
---
cd server
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Set environment variables
cp .env.example .env

# Run migrations
flask db init
flask db migrate
flask db upgrade

# Start server
flask run

## frontend Setup


cd client
npm install
npm start