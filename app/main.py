# from fastapi import FastAPI
# from app.api.routes import router

# app = FastAPI(title="Production RAG")
# 
# app.include_router(router)

from dotenv import load_dotenv
load_dotenv()

import logging
logging.basicConfig(level=logging.DEBUG)

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Production RAG")
app.include_router(router)
@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/query")
def query_rag(query: str):
    print("➡️ Incoming query:", query)

    try:
        response = query_engine.query(query)
        return {"answer": str(response)}

    except Exception as e:
        print("❌ RAG FAILURE:", repr(e))
        raise
