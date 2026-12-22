from pathlib import Path
from typing import Any
import joblib
from app.core.config import settings

_model_cache: Any = None


def get_model() -> Any:
    global _model_cache
    if _model_cache is None:
        model_path = Path(settings.MODEL_PATH)
        if model_path.exists() and model_path.stat().st_size > 0:
            _model_cache = joblib.load(model_path)
    return _model_cache
