from fastapi import APIRouter, HTTPException

from app.database.client import mongodb

router = APIRouter()


@router.get("/db-health")
async def database_health():

    try:
        await mongodb.client.admin.command("ping")

        return {
            "database": "connected"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )