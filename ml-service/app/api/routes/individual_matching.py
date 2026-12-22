from fastapi import APIRouter
from app.schemas.matching_request import MatchingRequest
from app.schemas.matching_response import MatchingResponse
from app.services.individual_matching_service import match_individuals

router = APIRouter()


@router.post("/individual", response_model=MatchingResponse)
async def match_individual_profiles(payload: MatchingRequest) -> MatchingResponse:
    return match_individuals(payload)
