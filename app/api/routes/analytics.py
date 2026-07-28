from fastapi import APIRouter, Depends

from app.repositories.analytics_repository import AnalyticsRepository

router = APIRouter()


# Helper function to inject the repository on demand
def get_analytics_repo() -> AnalyticsRepository:
    return AnalyticsRepository()


@router.post("/analytics/sample")
async def create_sample(
    repository: AnalyticsRepository = Depends(get_analytics_repo),
):
    document = {
        "name": "Saurabh",
        "department": "AI",
        "score": 95,
    }

    inserted_id = await repository.insert_one(document)

    return {"inserted_id": inserted_id}


@router.get("/analytics")
async def get_all(
    repository: AnalyticsRepository = Depends(get_analytics_repo),
):
    data = await repository.find_many({})

    for item in data:
        item["_id"] = str(item["_id"])

    return data