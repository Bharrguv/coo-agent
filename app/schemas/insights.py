from pydantic import BaseModel
from typing import List

class InsightsResponse(BaseModel):
    health:str
    completion_score: int
    summary: str
    bottleneck: List[str]
    recommendation: List[str]

    