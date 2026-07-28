from bson import ObjectId
from datetime import datetime

from app.database.client import mongodb


class SchemaService:

    async def list_collections(self):

        return await mongodb.database.list_collection_names()

    async def infer_schema(self, collection_name: str):

        collection = mongodb.database[collection_name]

        sample = await collection.find_one()

        if sample is None:
            return {}

        schema = {}

        for field, value in sample.items():

            schema[field] = self.get_type(value)

        return schema

    def get_type(self, value):

        if isinstance(value, ObjectId):
            return "ObjectId"

        if isinstance(value, str):
            return "string"

        if isinstance(value, bool):
            return "boolean"

        if isinstance(value, int):
            return "integer"

        if isinstance(value, float):
            return "float"

        if isinstance(value, list):
            return "array"

        if isinstance(value, dict):
            return "object"

        if isinstance(value, datetime):
            return "datetime"

        return type(value).__name__


schema_service = SchemaService()