from fastapi import APIRouter
from app.rag.retriever import retrieve
from app.rag.prompt import build_prompt
from app.rag.generator import generate

router = APIRouter()

# @router.post("/query")
# def query_rag(question: str):
#     context = retrieve(question)
#     prompt = build_prompt(context, question)
#     answer = generate(prompt)
#     return {"answer": answer}


@router.post("/query")
def query_rag(question: str):
    print("QUESTION:", question)

    prompt = retrieve_context(question)
    print("PROMPT:", prompt)

    answer = generate(prompt)
    print("ANSWER:", answer)

    return {"answer": answer}
