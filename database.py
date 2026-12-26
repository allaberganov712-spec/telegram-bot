import asyncio
from datetime import datetime, timezone
from pymongo import MongoClient
from config import config

_client = MongoClient(config.mongo_uri)
_db = _client[config.db_name]
users_col = _db["users"]
appeals_col = _db["appeals"]

async def get_user(user_id: int) -> dict | None:
    return await asyncio.to_thread(users_col.find_one, {"_id": user_id})

async def add_user(user_id: int, name: str, phone: str, username: str | None) -> None:
    doc = {
        "_id": user_id,
        "name": name,
        "phone": phone,
        "username": username,
        "created_at": datetime.now(timezone.utc),
    }
    await asyncio.to_thread(users_col.update_one, {"_id": user_id}, {"$set": doc}, upsert=True)

async def add_appeal(user_id: int, text: str) -> str:
    doc = {
        "user_id": user_id,
        "text": text,
        "status": "new",
        "created_at": datetime.now(timezone.utc),
    }
    res = await asyncio.to_thread(appeals_col.insert_one, doc)
    return str(res.inserted_id)

async def get_stats() -> tuple[int, int]:
    u_cnt = await asyncio.to_thread(users_col.count_documents, {})
    a_cnt = await asyncio.to_thread(appeals_col.count_documents, {})
    return u_cnt, a_cnt