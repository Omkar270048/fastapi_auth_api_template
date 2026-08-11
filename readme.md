Xampp login:
Server:   mysql
Username: fastapi_user
Password: fastapi_password
Database: fastapi_db


FastAPI      → http://localhost:8000
phpMyAdmin   → http://localhost:8080
MySQL        → localhost:3307

-------------------------------------

DATABASE MIGRATIONS

To create or update your database structure based on `models.py`, there are two main approaches:

---


### Alembic Migrations (Recommended & Best Practice)

**Alembic** is the official database migration tool for SQLAlchemy. It tracks changes in `models.py` and applies updates (creates, alters, or drops columns/tables) to your database without losing existing data.

#### Step 1: Install Alembic
```bash
pip install alembic
```

#### Step 2: Initialize Alembic in your project
Run this command from your root directory (`DRAWING-TOOL`):
```bash
alembic init alembic
```
This creates an `alembic/` folder and an `alembic.ini` configuration file.

---

#### Step 3: Configure Alembic

1. **In `alembic.ini`**: Set your PostgreSQL connection URL:
   ```ini
   sqlalchemy.url = postgresql://user:password@localhost:5432/your_database_name
   ```

2. **In `alembic/env.py`**: Link your SQLAlchemy `Base` so Alembic can detect your models:
   ```python
   # Inside alembic/env.py
   
   # 1. Import your Base model
   from app.database.models import Base
   
   # 2. Set target_metadata
   target_metadata = Base.metadata
   ```

---

#### Step 4: Generate and Apply Migrations

Whenever you create or edit `models.py`:

1. **Generate a migration script automatically:**
   ```bash
   alembic revision --autogenerate -m "create user table"
   ```
   *Alembic will inspect `models.py` and generate a python script inside `alembic/versions/` with the exact SQL changes needed.*

2. **Apply changes to the database:**
   ```bash
   alembic upgrade head
   ```

---
