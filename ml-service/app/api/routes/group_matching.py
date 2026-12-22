from fastapi import APIRouter
from app.schemas.group_request import GroupMatchingRequest
from app.schemas.matching_response import MatchingResponse
from app.services.group_matching_service import match_group

router = APIRouter()


@router.post("/group", response_model=MatchingResponse)
async def match_co_renter_group(payload: GroupMatchingRequest) -> MatchingResponse:
    return match_group(payload)
