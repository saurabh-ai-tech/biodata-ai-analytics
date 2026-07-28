from motor.motor_asyncio import AsyncIOMotorClient
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.config import settings


class MongoDB:

    def __init__(self):
        self.client: AsyncIOMotorClient | None = None
        self.database: AsyncIOMotorDatabase | None = None

    async def connect(self):
        """
        Create MongoDB connection
        """

        self.client = AsyncIOMotorClient(settings.MONGODB_URI)

        self.database = self.client[settings.DATABASE_NAME]

        print("✅ MongoDB Connected")

    async def disconnect(self):
        """
        Close MongoDB connection
        """

        if self.client:
            self.client.close()
            print("❌ MongoDB Disconnected")


mongodb = MongoDB()