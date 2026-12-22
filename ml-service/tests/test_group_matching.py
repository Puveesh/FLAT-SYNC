from app.schemas.group_request import GroupMatchingRequest
from app.schemas.user_features import UserFeatures
from app.services.group_matching_service import match_group


def test_match_group_handles_empty_members() -> None:
    response = match_group(GroupMatchingRequest(group_id=1, members=[], candidates=[]))
    assert response.results == []
