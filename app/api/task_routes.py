from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.db.dependencies import get_db
from app.repositories.task_repository import (get_all_tasks, get_task_by_id,complete_task,assign_owner)


router = APIRouter(prefix="/tasks",tags=["Tasks"])

@router.get("/")
def all_tasks(
    db:Session = Depends(get_db)

):
    return get_all_tasks(db)


@router.get("/{task_id}")
def one_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = get_task_by_id(db,task_id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task   

@router.patch("/{task_id}/complete")
def complete(
    task_id: int,
    db:Session = Depends(get_db)
):
    task = complete_task(db,task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return task

@router.patch("/{task_id}/assign")
def assign(
    task_id: int,
    request: AssignRequest,
    db: Session = Depends(get_db)
):
    task = assign_owner(
        db,
        task_id,
        request.owner
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task