from bson import ObjectId
from datetime import datetime

from app.database.client import mongodb


class QueryExecutor:

    async def execute(self, query: dict):
        # Safely extract collection key ('collection' or 'collections', str or list)
        raw_collection = query.get("collection") or query.get("collections")

        if isinstance(raw_collection, list):
            collection_name = raw_collection[0] if raw_collection else None
        else:
            collection_name = raw_collection

        if not collection_name:
            raise KeyError(
                f"No collection specified in query dictionary. Received keys: {list(query.keys())}"
            )

        collection = mongodb.database[collection_name]
        operation = query.get("operation", "find")

        if operation == "find":
            projection = query.get("projection", {})
            # Exclude _id by default if not explicitly configured in projection
            if "_id" not in projection:
                projection["_id"] = 0

            cursor = collection.find(
                query.get("filter", {}),
                projection,
            )

            result = await cursor.to_list(length=None)
            return self.serialize(result)

        elif operation == "aggregate":
            cursor = collection.aggregate(
                query.get("pipeline", [])
            )

            result = await cursor.to_list(length=None)
            return self.serialize(result)

        raise Exception(
            f"Unsupported operation: {operation}"
        )

    def serialize(self, data):
        """Recursively converts BSON ObjectIds and datetimes to JSON-safe values."""
        if isinstance(data, list):
            return [self.serialize(item) for item in data]
        elif isinstance(data, dict):
            return {key: self.serialize(value) for key, value in data.items()}
        elif isinstance(data, ObjectId):
            return str(data)
        elif isinstance(data, datetime):
            return data.isoformat()
        return data


query_executor = QueryExecutor()