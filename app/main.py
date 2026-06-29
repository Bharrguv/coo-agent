from fastapi import FastAPI

from app.db.database import Base, engine

from app.models.plan import Plan
from app.models.task import Task

from app.api.routes import router
from app.api.task_routes import router as task_router
from app.api.dashboard_routes import router as dashboard_router

app = FastAPI(
    title="COO Agent",
    version="1.0.0",
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routes
app.include_router(router)
app.include_router(task_router)
app.include_router(dashboard_router)