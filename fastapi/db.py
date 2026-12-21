"""MongoDB access layer for the FastAPI service."""

import os

from bson import ObjectId
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import PyMongoError

MONGO_URI = os.getenv(
    "MONGO_URI",
    os.getenv(
        "MONGO_URL",
        "mongodb://admin:adminadmin@mongodb:27017/?authSource=admin",
    ),
)
MONGO_DB = os.getenv("MONGO_DB", os.getenv("MONGO_DATABASE", "database"))
USER_COLLECTION = "user"

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[MONGO_DB]


def users() -> Collection:
    return db[USER_COLLECTION]


def _serialize(document: dict) -> dict:
    """Return a safe representation of a user (no password, string id)."""
    return {
        "id": str(document["_id"]),
        "username": document.get("username", ""),
    }


def _object_id(user_id: str) -> ObjectId:
    if not ObjectId.is_valid(user_id):
        raise ValueError("Invalid user id")
    return ObjectId(user_id)


def create_user(username: str, password: str) -> str:
    result = users().insert_one({"username": username, "password": password})
    return str(result.inserted_id)


def read_user() -> list[dict]:
    return [_serialize(document) for document in users().find()]


def find_user(user_id: str) -> dict | None:
    document = users().find_one({"_id": _object_id(user_id)})
    return _serialize(document) if document else None


def update_user(user_id: str, username: str, password: str) -> bool:
    result = users().update_one(
        {"_id": _object_id(user_id)},
        {"$set": {"username": username, "password": password}},
    )
    return result.matched_count > 0


def delete_user(user_id: str) -> bool:
    result = users().delete_one({"_id": _object_id(user_id)})
    return result.deleted_count > 0


def ping() -> bool:
    """Return True when MongoDB is reachable."""
    try:
        client.admin.command("ping")
        return True
    except PyMongoError:
        return False


if __name__ == "__main__":
    print(f"Database: {MONGO_DB}")
    print(f"MongoDB available: {ping()}")
    print(f"Users: {read_user()}")
