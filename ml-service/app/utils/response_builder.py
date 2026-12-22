from app.schemas.matching_response import MatchResult, MatchingResponse


def build_matching_response(results: list[MatchResult]) -> MatchingResponse:
    ordered = sorted(results, key=lambda item: item.compatibility_score, reverse=True)
    return MatchingResponse(results=ordered)
