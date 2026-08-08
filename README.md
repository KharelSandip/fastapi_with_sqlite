# FastAPI + SQLAlchemy User API

A simple CRUD (Create, Read, Update, Delete) API for managing users, built with **FastAPI** and **SQLAlchemy**, using **SQLite** as the database.

## What it does

This app lets you create, view, update, and delete "user" records through HTTP requests. Each user has a `name`, `email`, and `role`.

## Tech Stack

| Tool | Purpose |
|------|---------|
| FastAPI | Web framework to build the API |
| SQLAlchemy | ORM to talk to the database |
| SQLite | Lightweight database (stored in `users.db`) |
| Pydantic | Validates incoming/outgoing data |
| Uvicorn | Server to run the app |

## Project Structure

- **User (Database Model)** — defines the `users` table with columns: `id`, `name`, `email`, `role`.
- **UserCreate (Schema)** — defines what data is required when creating/updating a user.
- **UserResponse (Schema)** — defines what data is sent back in responses.
- **get_db()** — opens a database session for each request and closes it afterward.

## API Endpoints

| Method | Route | What it does |
|--------|-------|---------------|
| GET | `/` | Basic health check — confirms the API is running |
| GET | `/users/{user_id}` | Get a single user by ID |
| GET | `/users/` | Get a list of all users |
| POST | `/users/` | Create a new user |
| PUT | `/users/{user_id}` | Update an existing user |
| DELETE | `/users/{user_id}` | Delete a user |

## How to Run

```bash
pip install fastapi uvicorn sqlalchemy pydantic
python main.py
```

Then open your browser to:
- App: `http://127.0.0.1:8000`
- Interactive docs: `http://127.0.0.1:8000/docs`

## Example: Create a User

```bash
curl -X POST "http://127.0.0.1:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "role": "admin"}'
```

