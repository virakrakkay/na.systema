import os

from bson import ObjectId  # type: ignore[import-not-found]
from pymongo import AsyncMongoClient  # type: ignore[import-not-found]

DATABASE = "virak_mongodb"

# Inside Docker, use the compose service name "mongodb" and the internal port 27017.
MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://admin:adminadmin@mongodb:27017/?authSource=admin",
)

client = AsyncMongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
db = client[DATABASE]


# create collection
async def create_collection(name: str):
    if name not in await db.list_collection_names():
        await db.create_collection(name)


async def create_user(username: str, password: str):
    result = await db["users"].insert_one({"username": username, "password": password})
    print("created")
    return str(result.inserted_id)


async def read_user():
    result = []
    async for doc in db["users"].find():
        doc["_id"] = str(doc["_id"])  # ObjectId is not JSON serializable
        result.append(doc)
    print("readed")
    return result


async def update_user(id, username, password):
    await db["users"].update_one(
        {"_id": ObjectId(id)},
        {"$set": {"username": username, "password": password}},
    )
    print("updated")


async def delete_user(id):
    await db["users"].delete_one({"_id": ObjectId(id)})
    print("deleted")


if __name__ == "__main__":
    import asyncio

    async def main():
        await create_collection("users")
        print(await db.list_collection_names())

    asyncio.run(main())
