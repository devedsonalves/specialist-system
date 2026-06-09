from fastapi import APIRouter

from app.models.hardware import RecommendationRequest, RecommendationResponse
from app.services.recommendation_engine import build_recommendation

router = APIRouter(tags=["recommendations"])

@router.post("/recommendation", response_model=RecommendationResponse)
async def create_recommendation(payload: RecommendationRequest) -> RecommendationResponse:
    return build_recommendation(payload)
