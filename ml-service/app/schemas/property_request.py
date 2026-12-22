from pydantic import BaseModel
from app.schemas.user_features import UserFeatures


class PropertyFeatures(BaseModel):
    property_id: int
    monthly_rent: float = 0.0
    city: str = ""
    capacity: int = 1


class PropertyMatchingRequest(BaseModel):
    user: UserFeatures
    properties: list[PropertyFeatures] = []
