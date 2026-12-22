from app.schemas.user_features import UserFeatures


def detect_conflicts(user_a: UserFeatures, user_b: UserFeatures) -> list[str]:
    conflicts: list[str] = []
    if user_a.smoking != user_b.smoking:
        conflicts.append("smoking_preference_mismatch")
    if user_a.pets != user_b.pets:
        conflicts.append("pet_preference_mismatch")
    if abs(user_a.cleanliness_level - user_b.cleanliness_level) >= 3:
        conflicts.append("cleanliness_gap")
    return conflicts
