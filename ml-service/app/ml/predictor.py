from app.ml.feature_engineering import build_pair_features
from app.ml.model_loader import get_model
from app.schemas.user_features import UserFeatures


def predict_compatibility(user_a: UserFeatures, user_b: UserFeatures) -> float:
    model = get_model()
    features = build_pair_features(user_a, user_b)
    if model is not None and hasattr(model, "predict_proba"):
        return float(model.predict_proba([features])[0][1])
    cleanliness_score = max(0.0, 1.0 - features[0] * 0.2)
    return round((cleanliness_score + features[1] + features[2] + features[3]) / 4.0, 4)
