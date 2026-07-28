from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.client import mongodb


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Startup
    await mongodb.connect()

    yield

    # Shutdown
    await mongodb.disconnect()