from fastapi import (APIRouter,HTTPException)
from app.schemas.plan import (PlanRequest,PlanResponse,PlanDBResponse,ReviewRequest,ReviewResponse)
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import List
from app.db.dependencies import get_db
from app.repositories.plan_repository import (save_plan,get_all_plans,get_plan_by_id)
from app.agents.coordinate_agent import generate_coo_plan
from app.agents.review_agents import review_plan
from app.schemas.kpi import (
    KPIRequest,
    KPIResponse
)
from app.agents.kpi_agent import analyze_kpi

router = APIRouter()

# try:
#     plan = generate_coo_plan(request.goal)
# except Exception as e:
#     raise HTTPException(
#         status_code=500,
#         detail=str(e)
#     )

@router.get("/health")
def health_check():
    return{
        "status": "running"
    }

@router.post("/plan", response_model=PlanResponse)
def create_plan(
    request: PlanRequest,
    db: Session = Depends(get_db)
):
    plan = generate_coo_plan(request.goal)

    save_plan(
        db=db,
        goal=request.goal,
        plan=plan
    )

    return PlanResponse(**plan)


@router.get("/plans",response_model=List[PlanDBResponse])
def get_plans(
    db: Session = Depends(get_db)

):
    plans = get_all_plans(db)
    return plans

@router.get("/plan/{plan_id}", response_model=PlanDBResponse)
def get_plan(plan_id: int, db:Session = Depends(get_db)):
    plan = get_plan_by_id(
        db,
        plan_id
    )
    if not plan:
        raise HTTPException(
            status_code= 404,
            detail="Plan not found"
        )
    return plan

@router.post("/plans/{plan_id}/review")
def review_saved_plan(
    plan_id: int,
    request: ReviewRequest,
    db: Session = Depends(get_db)
):

    # Fetch plan from database
    plan = get_plan_by_id(
        db=db,
        plan_id=plan_id
    )

    # Check if plan exists
    if not plan:
        raise HTTPException(
            status_code=404,
            detail="Plan not found"
        )

    # Ask review agent
    answer = review_plan(
        plan=plan,
        question=request.question
    )

    return ReviewResponse(
        answer=answer
    )

@router.post("/kpi",response_model=KPIResponse)
def kpi_analysis(
    request:KPIRequest
):
    result = analyze_kpi(
        request.total_tasks,
        request.completed_tasks
    )

    return KPIResponse(**result)