from fastapi import APIRouter
from app.schemas.request import SkillGapRequest
from app.schemas.response import SkillGapResponse, SkillGapItem
from app.utils.preprocess import extract_skills_from_text, get_resources_for_skill

router = APIRouter(tags=["Skill Gap Analysis"])


@router.post("/skill-gap", response_model=SkillGapResponse)
async def get_skill_gap(req: SkillGapRequest):
    """
    For a user-job pair, returns missing skills ranked by importance
    along with curated learning resources.
    """
    user_skills_lower = set(s.lower() for s in req.user_skills)
    
    # Extract required skills from job description
    required_skills = extract_skills_from_text(req.job_description)
    
    # Find missing skills
    missing = []
    for skill in required_skills:
        if skill.lower() not in user_skills_lower:
            resources = get_resources_for_skill(skill)
            missing.append(
                SkillGapItem(
                    skill=skill,
                    importance=0.8,  # Would be ML-computed in production
                    frequency_in_role=0.7,
                    resources=resources[:3]
                )
            )
    
    # Sort by importance
    missing.sort(key=lambda x: x.importance, reverse=True)
    
    # Estimate learning time (rough heuristic: 2 weeks per major skill)
    estimated_weeks = max(len(missing) * 2, 1) if missing else 0
    
    return SkillGapResponse(
        missing_skills=missing,
        estimated_weeks_to_ready=estimated_weeks,
        total_gaps=len(missing)
    )
