from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
# from app.vectorstore.chroma import get_chroma_collection

# def embed_and_store(chunks):
#     embed_model = GoogleGenAIEmbedding(model="models/embedding-001")
#     collection = get_chroma_collection()

#     for chunk in chunks:
#         embedding = embed_model.get_text_embedding(chunk["text"])
#         collection.add(
#             documents=[chunk["text"]],
#             metadatas=[chunk["metadata"]],
#             ids=[chunk["id"]],
#             embeddings=[embedding]
#         )

# from app.vectorstore.chroma_client import get_chroma_collection

from app.vectorstore.chroma import get_chroma_collection

def embed_and_store(chunks):
    collection = get_chroma_collection()

    documents = []
    metadatas = []
    ids = []

    for i, chunk in enumerate(chunks):
        documents.append(chunk["text"])
        ids.append(str(chunk["id"]))

        # Remove None values
        clean_metadata = {
            k: v for k, v in chunk["metadata"].items()
            if v is not None
        }

        # ✅ GUARANTEE NON-EMPTY METADATA (CRITICAL)
        if not clean_metadata:
            clean_metadata = {
                "source": "mongo"
            }

        metadatas.append(clean_metadata)

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print(f"✅ Successfully ingested {len(documents)} documents into Chroma")
