from fastapi import APIRouter

from app.api.routes import (
    analytics,
    chat,
    database,
    health,
    intent,
    schema,
)

router = APIRouter()

router.include_router(health.router, tags=["Health"])
router.include_router(database.router, tags=["Database"])
router.include_router(analytics.router, tags=["Analytics"])
router.include_router(schema.router, tags=["Schema"])
router.include_router(intent.router, tags=["Intent"])
router.include_router(chat.router, tags=["Chat"])