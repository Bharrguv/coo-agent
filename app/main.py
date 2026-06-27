from fastapi import FastAPI
from app.api.routes import router
from app.db.database import engine
from app.models.plan import Plan
from app.db.database import Base, engine
from app.models.task import Task
from app.api.task_routes import router as task_router

app = FastAPI(
    title = "COO agent",
    version = "1.0.0"
)

app.include_router(router)
Base.metadata.create_all(bind=engine)

app.include_router(task_router)