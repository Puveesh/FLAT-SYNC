from app.ml.predictor import predict_compatibility
from app.schemas.user_features import UserFeatures


def score_pair(user_a: UserFeatures, user_b: UserFeatures) -> float:
    return predict_compatibility(user_a, user_b)
