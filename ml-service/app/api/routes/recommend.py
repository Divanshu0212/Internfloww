from fastapi import APIRouter
from app.schemas.request import RecommendRequest
from app.schemas.response import RecommendResponse, RecommendedJob, MatchBreakdown

router = APIRouter(tags=["Recommendations"])


@router.post("/recommend/", response_model=RecommendResponse)
async def get_recommendations(req: RecommendRequest):
    """
    Get ML-powered job recommendations for a user.
    Returns job IDs ranked by match score.
    """
    # In production, this would query the job database and run the hybrid model
    # For now, return a structured response that the job service can use
    
    # This endpoint is called by the job service to get ranked job IDs
    # The actual job data is served by the job service
    
    recommendations = []
    
    # Placeholder: return mock IDs with scores
    # In production, this queries the model against all active jobs
    for i in range(min(req.limit, 20)):
        score = max(95 - i * 4.5, 10)
        recommendations.append(
            RecommendedJob(
                job_id=i + 1,
                match_score=round(score, 1),
                breakdown=MatchBreakdown(
                    skills_match=round(score * 0.4, 1),
                    success_probability=round(score * 0.3, 1),
                    culture_fit=round(score * 0.2, 1),
                    timeline_fit=round(score * 0.1, 1),
                )
            )
        )
    
    return RecommendResponse(
        user_id=req.user_id,
        recommendations=recommendations,
        total_available=len(recommendations)
    )
