import chromadb
from app.core.config import CHROMA_PERSIST_DIR

def get_chroma_collection():
    client = chromadb.Client(
        chromadb.config.Settings(
            persist_directory=CHROMA_PERSIST_DIR
        )
    )

    return client.get_or_create_collection("timetable_v1")
