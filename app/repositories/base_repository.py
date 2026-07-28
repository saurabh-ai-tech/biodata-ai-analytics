from motor.motor_asyncio import AsyncIOMotorCollection

from app.database.client import mongodb


class BaseRepository:
    """
    Base repository that provides common CRUD operations.
    """

    def __init__(self, collection_name: str):
        self.collection: AsyncIOMotorCollection = (
            mongodb.database[collection_name]
        )

    async def find_one(self, query: dict):
        return await self.collection.find_one(query)

    async def find_many(self, query: dict):
        cursor = self.collection.find(query)
        return await cursor.to_list(length=None)

    async def insert_one(self, document: dict):
        result = await self.collection.insert_one(document)
        return str(result.inserted_id)

    async def update_one(self, query: dict, update: dict):
        result = await self.collection.update_one(
            query,
            {"$set": update},
        )

        return result.modified_count

    async def delete_one(self, query: dict):
        result = await self.collection.delete_one(query)

        return result.deleted_count