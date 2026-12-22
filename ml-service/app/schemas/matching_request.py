from pydantic import BaseModel
from app.schemas.user_features import UserFeatures


class MatchingRequest(BaseModel):
    target_user: UserFeatures
    candidates: list[UserFeatures] = []
