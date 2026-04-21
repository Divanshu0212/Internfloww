from pydantic import BaseModel
from typing import Optional


class MatchRequest(BaseModel):
    user_id: int
    job_id: int
    user_skills_text: str
    job_description: str
    culture_fit: float = 0.5
    timeline_fit: float = 0.5


class RecommendRequest(BaseModel):
    user_id: int
    user_skills: list[str] = []
    user_skills_text: str = ""
    preferred_locations: list[str] = []
    preferred_roles: list[str] = []
    limit: int = 20


class SkillGapRequest(BaseModel):
    user_skills: list[str]
    job_description: str
    job_category: str = "software_engineering"
    job_id: Optional[int] = None
