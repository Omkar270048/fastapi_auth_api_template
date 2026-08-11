from fastapi import FastAPI
from app.database import engine
from app.database.models import Base
from app.database import models
from app.routes.auth.controller import auth_router

app = FastAPI(title="Drawing Tool API")

# CREATE TABLES IN DATABASE
models.Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "FastAPI is running!"
    }