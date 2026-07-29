from pymongo import MongoClient

URI = "mongodb+srv://saurabh01ece_db_user:JgUp6kPe6DE0OT4d@cluster0.ebkzedf.mongodb.net/biodata-clone?retryWrites=true&w=majority"

try:
    client = MongoClient(URI)

    print(client.admin.command("ping"))
    print(client.list_database_names())

    print("✅ Connection Successful")

except Exception as e:
    print("❌ Error")
    print(e)