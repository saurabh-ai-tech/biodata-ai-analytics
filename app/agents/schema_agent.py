from app.services.schema_service import schema_service


class SchemaAgent:

    async def execute(self):

        collections = await schema_service.list_collections()

        schema = {}

        for collection in collections:
            schema[collection] = await schema_service.infer_schema(collection)

        return schema


schema_agent = SchemaAgent()