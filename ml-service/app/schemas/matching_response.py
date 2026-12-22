from pydantic import BaseModel


class MatchResult(BaseModel):
    target_id: int
    compatibility_score: float
    conflicts: list[str] = []


class MatchingResponse(BaseModel):
    results: list[MatchResult] = []
