from app.schemas.user_features import UserFeatures


def validate_budget_range(user: UserFeatures) -> bool:
    return user.budget_min <= user.budget_max
