import os
from typing import Dict, Any
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError
from dotenv import load_dotenv

load_dotenv()

def get_client() -> MongoClient:
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    return MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)

def get_collection():
    client = get_client()
    try:
        client.admin.command("ping")
    except ServerSelectionTimeoutError as e:
        raise ConnectionError(f"Erro de conexão: {e}")
    db_name = os.getenv("DB_NAME", "crud_db")
    coll_name = os.getenv("COLLECTION_NAME", "people")
    return client[db_name][coll_name]

def create_one(doc: Dict[str, Any]) -> str:
    coll = get_collection()
    result = coll.insert_one(doc)
    return str(result.inserted_id)

def read_many(filter_: Dict[str, Any]):
    coll = get_collection()
    return list(coll.find(filter_))

def update_many(filter_: Dict[str, Any], update_fields: Dict[str, Any]) -> int:
    coll = get_collection()
    if not any(k.startswith("$") for k in update_fields.keys()):
        update_fields = {"$set": update_fields}
    result = coll.update_many(filter_, update_fields)
    return result.modified_count

def delete_many(filter_: Dict[str, Any]) -> int:
    coll = get_collection()
    result = coll.delete_many(filter_)
    return result.deleted_count
