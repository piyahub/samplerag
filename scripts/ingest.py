from app.ingestion.mongo_loader import load_mongo_documents
from app.ingestion.preprocessor import preprocess
from app.ingestion.chunker import chunk_documents
from app.ingestion.embedder import embed_and_store

docs = load_mongo_documents()
processed = preprocess(docs)
chunks = chunk_documents(processed)
embed_and_store(chunks)

print("Ingestion completed.")
