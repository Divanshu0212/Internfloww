from fastapi import APIRouter
from app.schemas.request import MatchRequest
from app.schemas.response import MatchResponse, MatchBreakdown
from app.models.hybrid import get_encoder
from app.utils.cache import get_cached_score, cache_score

router = APIRouter(tags=["Match Score"])


@router.post("/match/score", response_model=MatchResponse)
async def get_match_score(req: MatchRequest):
    """
    Returns a 0-100 match score for a user-job pair,
    broken down into: skills, success_probability, culture_fit, timeline_fit.
    """
    cache_key = f"match:{req.user_id}:{req.job_id}"
    cached = await get_cached_score(cache_key)
    if cached:
        return MatchResponse(**cached)

    # Get BERT semantic similarity
    encoder = get_encoder()
    skills_similarity = encoder.get_similarity(req.user_skills_text, req.job_description)
    
    # Scale to 0-100
    skills_score = min(max(skills_similarity * 100, 0), 100)
    
    # Success probability (based on skills match + heuristic)
    success_prob = min(skills_score * 0.8 + req.culture_fit * 20, 100)
    
    # Culture and timeline from request features
    culture_score = req.culture_fit * 100
    timeline_score = req.timeline_fit * 100
    
    # Weighted total
    total = (skills_score * 0.4 + success_prob * 0.3 + 
             culture_score * 0.2 + timeline_score * 0.1)

    result = MatchResponse(
        user_id=req.user_id,
        job_id=req.job_id,
        total_score=round(total, 1),
        breakdown=MatchBreakdown(
            skills_match=round(skills_score, 1),
            success_probability=round(success_prob, 1),
            culture_fit=round(culture_score, 1),
            timeline_fit=round(timeline_score, 1),
        )
    )
    
    await cache_score(cache_key, result.model_dump(), ttl=3600)
    return result
