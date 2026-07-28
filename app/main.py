from fastapi import FastAPI

from app.api.router import router
from app.core.config import settings
from app.database.connection import lifespan

app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "AI Analytics Backend Running"
    }
