from pydantic import BaseModel, Field


class UserFeatures(BaseModel):
    user_id: int
    budget_min: float = 0.0
    budget_max: float = 0.0
    cleanliness_level: int = Field(default=3, ge=1, le=5)
    sleep_schedule: str = "flexible"
    smoking: bool = False
    pets: bool = False
    food_preference: str = "any"
    city: str = ""
