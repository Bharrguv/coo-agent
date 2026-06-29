from fastapi import (APIRouter,HTTPException)
from app.schemas.plan import (PlanRequest,PlanResponse,PlanDBResponse,ReviewRequest,ReviewResponse)
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import List
from app.db.dependencies import get_db
from app.repositories.plan_repository import (save_plan,get_all_plans,get_plan_by_id)
from app.workflows.coo_graph import graph
from app.agents.review_agents import review_plan
from app.schemas.kpi import (
    KPIRequest,
    KPIResponse
)
from app.schemas.assignment import (
    AssignmentRequest,
    AssignmentResponse
)

from app.agents.assignment_agent import assign_task
from app.agents.kpi_agent import generate_kpis
from app.services.workflow_service import execute_workflow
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
    result = graph.invoke(
    {
        "goal": request.goal
    }
)

    saved_plan = save_plan(
       db=db,
    goal=request.goal,
    plan=result["plan"]
    )

    save_tasks(
        db=db,
        plan_id=saved_plan.id,
        projects=plan["plan"]["projects"],
        assignments=plan["assignments"]
    )

    return PlanResponse(**result["plan"])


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
    result = generate_kpis(
        request.total_tasks,
        request.completed_tasks
    )

    return KPIResponse(**result)

@router.post("/assign",response_model=AssignmentResponse)
def assign_task_endpoint(
    request: AssignmentRequest
):
    result = assign_task(
        request.title,
        request.description
    )
    return AssignmentResponse(**result)

@router.post("/workflow")
def run_workflow(request: PlanRequest):
    result = execute_workflow(
        request.goal

    )
    return result
