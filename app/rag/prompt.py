def build_prompt(context, question):
    joined = "\n".join(context)

    return f"""
You are a timetable assistant.
Use only the context below.

Context:
{joined}

Question:
{question}

If answer not found, say "Data not available".
"""
