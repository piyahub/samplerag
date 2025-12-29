# from llama_index.llms.google_genai import GoogleGenAI

# def generate(prompt):
#     llm = GoogleGenAI(model="models/gemini-1.5-flash-latest", temperature=0.2)
#     return llm.complete(prompt).text

from llama_index.llms.google_genai import GoogleGenAI

def generate(prompt: str):
    if not prompt or prompt.strip() == "":
        return "No relevant information found in the knowledge base."

    llm = GoogleGenAI(
        model="models/gemini-1.5-flash-latest",
        temperature=0.2
    )

    response = llm.complete(prompt)
    return response.text
