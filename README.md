# FastAPI Authentication Module

A robust authentication system built with **FastAPI**, **PostgreSQL**, and **JWT** tokens. This project provides user registration, login, and token-based authentication with refresh token support.

## Features

- ✅ User Registration with email validation
- ✅ User Login with password authentication
- ✅ JWT Access & Refresh Tokens
- ✅ Password hashing with bcrypt
- ✅ Protected routes with token verification
- ✅ PostgreSQL database integration
- ✅ SQLAlchemy ORM
- ✅ Pydantic request/response validation
- ✅ Docker & Docker Compose support
- ✅ pgAdmin web interface for database management

## Prerequisites

- Docker & Docker Compose
- Python 3.8+ (if running locally without Docker)

## Project Structure

```
.
├── app/
│   ├── main.py                 # Application entry point
│   ├── database/
│   │   ├── __init__.py
│   │   └── models.py           # SQLAlchemy models
│   ├── routes/
│   │   └── auth/
│   │       ├── controller.py   # Route handlers
│   │       ├── schema.py       # Pydantic schemas
│   │       └── views.py        # Business logic
│   └── utils/
│       ├── jwt_handle.py       # JWT token utilities
│       └── response_handle.py  # Response formatting
├── docker-compose.yml          # Docker services configuration
├── Dockerfile                  # FastAPI app container
├── requirements.txt            # Python dependencies
└── readme.md                   # This file
```

## Quick Start with Docker

### 1. Clone or navigate to the project directory

```bash
cd fastapi_auth_api_template
```

### 2. Create `.env` file

Create a `.env` file in the project root with the following variables:

```env
POSTGRES_DB=fastapi_db
POSTGRES_USER=fastapi_user
POSTGRES_PASSWORD=fastapi_password
PGADMIN_DEFAULT_EMAIL=admin@admin.com
PGADMIN_DEFAULT_PASSWORD=admin
```

### 3. Start the services

```bash
docker-compose up -d
```

### 4. Access the services

- **FastAPI API**: http://localhost:8000
- **API Documentation (Swagger)**: http://localhost:8000/docs
- **pgAdmin (Database UI)**: http://localhost:8080
- **PostgreSQL**: localhost:5432

## Local Development Setup

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set environment variables

Create a `.env` file with the required variables (see above).

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

## API Endpoints

### Authentication Routes

#### Register a new user
```
POST /auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure_password"
}

Response (201):
{
  "id": "uuid",
  "username": "john_doe",
  "email": "john@example.com",
  "is_active": true,
  "created_at": "2024-08-11T10:30:00"
}
```

#### Login
```
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "secure_password"
}

Response (200):
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

#### Refresh Token
```
POST /auth/refresh-token
Content-Type: application/json

{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}

Response (200):
{
  "access_token": "new_access_token",
  "token_type": "bearer"
}
```

## Authentication

Protected routes require an Authorization header with a Bearer token:

```
Authorization: Bearer <access_token>
```

Example:
```bash
curl -H "Authorization: Bearer your_access_token" http://localhost:8000/protected-route
```

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `POSTGRES_DB` | Database name | `fastapi_db` |
| `POSTGRES_USER` | Database user | `fastapi_user` |
| `POSTGRES_PASSWORD` | Database password | `fastapi_password` |
| `POSTGRES_HOST` | Database host (Docker) | `postgres_db_drawing` |
| `PGADMIN_DEFAULT_EMAIL` | pgAdmin login email | `admin@admin.com` |
| `PGADMIN_DEFAULT_PASSWORD` | pgAdmin login password | `admin` |

## Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **sqlalchemy** - ORM
- **psycopg2-binary** - PostgreSQL adapter
- **pydantic** - Data validation
- **PyJWT** - JWT token handling
- **passlib[bcrypt]** - Password hashing
- **email-validator** - Email validation
- **cryptography** - Cryptographic library

## Docker Commands

### View logs
```bash
docker logs -f fastapi_app
docker logs -f postgres_db_drawing
```

### Stop services
```bash
docker-compose down
```

### Remove volumes (reset database)
```bash
docker-compose down -v
```

### Rebuild containers
```bash
docker-compose up -d --build
```

## Troubleshooting

### Database connection issues
- Ensure PostgreSQL container is healthy: `docker ps`
- Check logs: `docker logs postgres_db_drawing`
- Verify environment variables in `.env`

### Port already in use
- FastAPI: Change port in `docker-compose.yml` (8000:8000)
- pgAdmin: Change port in `docker-compose.yml` (8080:80)
- PostgreSQL: Change port in `docker-compose.yml` (5432:5432)

### Token errors
- Ensure token hasn't expired
- Check that you're using the access_token, not refresh_token
- Verify Authorization header format: `Bearer <token>`

## License

This project is open source

## Support

For issues or questions, please refer to the FastAPI documentation: https://fastapi.tiangolo.com/

