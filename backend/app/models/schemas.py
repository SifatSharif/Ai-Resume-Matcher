from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class MatchRequest(BaseModel):
    job_description: str = Field(..., min_length=30)

class MatchResponse(BaseModel):
    match_score: int
    semantic_score: float
    skill_score: float
    extracted_skills: Dict[str, List[str]]  # {"resume": [...], "jd": [...]}
    missing_skills: List[str]
    suggestions: List[str]
    stored_id: Optional[str] = None