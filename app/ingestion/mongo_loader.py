from pymongo import MongoClient
from app.core.config import MONGO_URI, MONGO_DB, MONGO_COLLECTION

def load_mongo_documents():
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    collection = db[MONGO_COLLECTION]

    docs = []
    for doc in collection.find():
        docs.append(doc)

    return docs
