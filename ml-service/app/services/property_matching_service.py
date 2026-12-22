from app.schemas.matching_response import MatchResult, MatchingResponse
from app.schemas.property_request import PropertyMatchingRequest
from app.utils.response_builder import build_matching_response


def match_properties(payload: PropertyMatchingRequest) -> MatchingResponse:
    results: list[MatchResult] = []
    for prop in payload.properties:
        in_budget = payload.user.budget_min <= prop.monthly_rent <= payload.user.budget_max
        score = 1.0 if in_budget else 0.4
        conflicts = [] if in_budget else ["budget_mismatch"]
        results.append(
            MatchResult(
                target_id=prop.property_id,
                compatibility_score=score,
                conflicts=conflicts,
            )
        )
    return build_matching_response(results)
