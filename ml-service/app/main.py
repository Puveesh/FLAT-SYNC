from fastapi import FastAPI
from app.api.routes import (
    group_matching,
    health,
    individual_matching,
    property_matching,
)
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(title=settings.APP_NAME, version="0.1.0")

app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(individual_matching.router, prefix="/api/v1/match", tags=["Individual Matching"])
app.include_router(group_matching.router, prefix="/api/v1/match", tags=["Group Matching"])
app.include_router(property_matching.router, prefix="/api/v1/match", tags=["Property Matching"])
