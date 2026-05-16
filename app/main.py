from fastapi import FastAPI
from app.database.db import engine, Base
from app.routes import task_route
import app.models.task_model  # registers models with Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management API")

app.include_router(task_route.router)
