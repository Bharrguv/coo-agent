from fastapi import APIRouter
from app.schemas.plan import (PlanRequest,PlanResponse)
from app.agents.coo_agents import generate_plan
from sqlalchemy.orm import Session
from fastapi import Depends

from app.db.dependencies import get_db
from app.repositories.plan_repository import save_plan
router = APIRouter()

@router.get("/")
def health_check():
    return{
        "status": "running"
    }

@router.post("/plan",response_model=PlanResponse)
def create_plan(request: PlanRequest,db: Session = Depends(get_db)):
    plan = generate_plan(request.goal)
    save_plan(
            db=db,
            goal=request.goal,
            plan=plan
        )
    return PlanResponse(**plan)


