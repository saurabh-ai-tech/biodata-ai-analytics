from fastapi import APIRouter

from app.services.schema_service import schema_service

router = APIRouter()


@router.get("/schema")

async def get_database_schema():

    collections = await schema_service.list_collections()

    result = {}

    for collection in collections:

        result[collection] = await schema_service.infer_schema(collection)

    return result