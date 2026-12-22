from fastapi import APIRouter
from app.schemas.matching_response import MatchingResponse
from app.schemas.property_request import PropertyMatchingRequest
from app.services.property_matching_service import match_properties

router = APIRouter()


@router.post("/property", response_model=MatchingResponse)
async def match_property_listings(payload: PropertyMatchingRequest) -> MatchingResponse:
    return match_properties(payload)
