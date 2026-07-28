import asyncio
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()


async def check_remote_connection():
    mongo_uri = os.getenv("MONGO_URI")
    db_name = os.getenv("MONGO_DB_NAME", "analytics_db")

    client = AsyncIOMotorClient(mongo_uri)
    db = client[db_name]

    try:
        # Ping the database server
        await db.command("ping")
        server_address = client.address

        print("\n==================================================")
        print(f"✅ CONNECTION SUCCESSFUL!")
        print(f"🌐 Connected Host: {server_address[0]}:{server_address[1]}")
        print(f"📦 Database Name: '{db.name}'")
        print("==================================================")

        collections = await db.list_collection_names()
        print(f"📂 Collections Found ({len(collections)}): {collections}")

        for col_name in collections:
            count = await db[col_name].count_documents({})
            print(f"   • {col_name}: {count} documents")

    except Exception as e:
        print(f"\n❌ CONNECTION FAILED: {e}")


if __name__ == "__main__":
    asyncio.run(check_remote_connection())