from app.ml.compatibility_scorer import score_pair
from app.ml.conflict_analyzer import detect_conflicts
from app.schemas.group_request import GroupMatchingRequest
from app.schemas.matching_response import MatchResult, MatchingResponse
from app.utils.response_builder import build_matching_response


def match_group(payload: GroupMatchingRequest) -> MatchingResponse:
    if not payload.members:
        return build_matching_response([])
    results: list[MatchResult] = []
    for candidate in payload.candidates:
        scores = [score_pair(member, candidate) for member in payload.members]
        avg_score = sum(scores) / len(scores)
        conflicts: list[str] = []
        for member in payload.members:
            conflicts.extend(detect_conflicts(member, candidate))
        results.append(
            MatchResult(
                target_id=candidate.user_id,
                compatibility_score=round(avg_score, 4),
                conflicts=sorted(set(conflicts)),
            )
        )
    return build_matching_response(results)
