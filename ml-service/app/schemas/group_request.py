from pydantic import BaseModel
from app.schemas.user_features import UserFeatures


class GroupMatchingRequest(BaseModel):
    group_id: int
    members: list[UserFeatures] = []
    candidates: list[UserFeatures] = []
