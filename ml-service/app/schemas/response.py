from pydantic import BaseModel
from typing import Optional


class MatchBreakdown(BaseModel):
    skills_match: float
    success_probability: float
    culture_fit: float
    timeline_fit: float


class MatchResponse(BaseModel):
    user_id: int
    job_id: int
    total_score: float
    breakdown: MatchBreakdown


class RecommendedJob(BaseModel):
    job_id: int
    match_score: float
    breakdown: MatchBreakdown


class RecommendResponse(BaseModel):
    user_id: int
    recommendations: list[RecommendedJob]
    total_available: int


class SkillGapItem(BaseModel):
    skill: str
    importance: float  # 0-1
    frequency_in_role: float  # 0-1
    resources: list[str] = []


class SkillGapResponse(BaseModel):
    missing_skills: list[SkillGapItem]
    match_score: Optional[float] = None
    estimated_weeks_to_ready: int
    total_gaps: int
