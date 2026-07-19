
# Expense Tracker API

A secure REST API for managing personal expenses built using FastAPI, SQLAlchemy, SQLite, and JWT authentication.

## Features

- User registration and login
- JWT-based authentication
- Secure password hashing using bcrypt
- Create, Read, Update, and Delete (CRUD) expenses
- User-specific expense management
- Filter expenses by category
- Interactive API documentation with Swagger UI

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Passlib (bcrypt)
- Uvicorn

## Project Structure

```
Expense-Tracker-API/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── crud.py
│   └── routers/
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger API documentation:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /signup | Register a new user |
| POST | /login | Login and receive JWT token |

### Expenses

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /expenses | Create a new expense |
| GET | /expenses | Get all expenses |
| PUT | /expenses/{id} | Update an expense |
| DELETE | /expenses/{id} | Delete an expense |

## Authentication Flow

1. Register a new account.
2. Log in using your credentials.
3. Receive a JWT access token.
4. Click **Authorize** in Swagger UI and paste the token.
5. Access protected expense endpoints.

## Future Improvements

- Expense analytics dashboard
- Monthly reports
- PostgreSQL support
- Docker deployment
- Cloud deployment

## Author

**Chiluvuri Yasasvi**