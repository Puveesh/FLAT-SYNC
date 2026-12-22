from app.schemas.matching_request import MatchingRequest
from app.schemas.user_features import UserFeatures
from app.services.individual_matching_service import match_individuals


def test_match_individuals_returns_sorted_results() -> None:
    target = UserFeatures(user_id=1, cleanliness_level=4, smoking=False, pets=False)
    candidates = [
        UserFeatures(user_id=2, cleanliness_level=1, smoking=True, pets=True),
        UserFeatures(user_id=3, cleanliness_level=4, smoking=False, pets=False),
    ]
    response = match_individuals(MatchingRequest(target_user=target, candidates=candidates))
    assert response.results[0].target_id == 3
