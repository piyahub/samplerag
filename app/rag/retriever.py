from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from app.vectorstore.chroma import get_chroma_collection

def retrieve(query, k=5):
    embed_model = GoogleGenAIEmbedding(model="models/embedding-001")
    query_embedding = embed_model.get_text_embedding(query)

    collection = get_chroma_collection()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return results["documents"][0]
