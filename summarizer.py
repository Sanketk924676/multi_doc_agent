from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(query, context_docs):

    if not context_docs:
        return "The topic was not found in the uploaded documents."

    context = "\n\n".join(doc.page_content for doc in context_docs)

    prompt = f"""
Answer ONLY using the provided context.

Context:
{context}

Question:
{query}

If answer not found, say:
"The topic was not found in the uploaded documents."
"""

    completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return completion.choices[0].message.content