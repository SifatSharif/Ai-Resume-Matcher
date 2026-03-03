from typing import Optional, Dict, Any
from pymongo import MongoClient
from bson import ObjectId

_client = None
_col = None

def init_mongo(uri: str, db: str = "ats", collection: str = "matches"):
    global _client, _col
    _client = MongoClient(uri)
    _col = _client[db][collection]

def save_result(doc: Dict[str, Any]) -> Optional[str]:
    if _col is None:
        return None
    res = _col.insert_one(doc)
    return str(res.inserted_id)