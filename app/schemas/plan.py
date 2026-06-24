from pydantic import BaseModel 
from typing import List

class Task(BaseModel):
    title:str
    description: str
    priority: str

class Project(BaseModel):
    name: str
    tasks: List[Task]

class PlanResponse(BaseModel):
    goal: str
    projects: List[Project]


class PlanRequest(BaseModel):
    goal:str  