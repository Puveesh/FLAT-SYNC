from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "FlatMate ML Matching Service"
    APP_ENV: str = "development"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    MODEL_PATH: str = "models/random_forest.joblib"
    API_KEY: str = "change-me-in-production"

    class Config:
        env_file = ".env"


settings = Settings()
