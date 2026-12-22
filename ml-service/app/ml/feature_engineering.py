from app.schemas.user_features import UserFeatures


def build_pair_features(user_a: UserFeatures, user_b: UserFeatures) -> list[float]:
    cleanliness_diff = abs(user_a.cleanliness_level - user_b.cleanliness_level)
    same_smoking = float(user_a.smoking == user_b.smoking)
    same_pets = float(user_a.pets == user_b.pets)
    same_sleep = float(user_a.sleep_schedule == user_b.sleep_schedule)
    return [float(cleanliness_diff), same_smoking, same_pets, same_sleep]
