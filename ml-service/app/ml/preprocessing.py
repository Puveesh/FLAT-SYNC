from app.schemas.user_features import UserFeatures


def normalize_user_features(user: UserFeatures) -> dict[str, float | int | bool | str]:
    return user.model_dump()
