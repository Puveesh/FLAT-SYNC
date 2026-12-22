from app.ml.predictor import predict_compatibility
from app.schemas.user_features import UserFeatures


def test_predict_compatibility_in_unit_interval() -> None:
    user_a = UserFeatures(user_id=1)
    user_b = UserFeatures(user_id=2)
    score = predict_compatibility(user_a, user_b)
    assert 0.0 <= score <= 1.0
