from pydantic import BaseModel 
from typing import List

class Task(BaseModel):
    title:str
    description: str
    priority: str

class Project(BaseModel):
    name: str
    tasks: List[Task]

class Assignment(BaseModel):
    task: str
    owner: str

class ReviewRequest(BaseModel):
    question: str

class ReviewResponse(BaseModel):
    answer: str
class PlanResponse(BaseModel):
    goal: str
    projects: List[Project]
    assignments: List[Assignment]


class PlanRequest(BaseModel):
    goal:str  

class PlanDBResponse(BaseModel):
    id: int
    goal: str
    plan_json: str

    class Config:
        from_attributes = True

