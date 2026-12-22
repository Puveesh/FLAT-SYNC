from app.ml.compatibility_scorer import score_pair
from app.ml.conflict_analyzer import detect_conflicts
from app.schemas.matching_request import MatchingRequest
from app.schemas.matching_response import MatchResult, MatchingResponse
from app.utils.response_builder import build_matching_response


def match_individuals(payload: MatchingRequest) -> MatchingResponse:
    results = [
        MatchResult(
            target_id=candidate.user_id,
            compatibility_score=score_pair(payload.target_user, candidate),
            conflicts=detect_conflicts(payload.target_user, candidate),
        )
        for candidate in payload.candidates
    ]
    return build_matching_response(results)
