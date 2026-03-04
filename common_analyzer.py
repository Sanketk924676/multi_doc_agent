from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_common_summary(query, context_docs):

    if not context_docs:
        return None

    combined = "\n\n".join(
        f"Source: {doc.metadata.get('source')}\n{doc.page_content}"
        for doc in context_docs
    )

    prompt = f"""
Topic: {query}

Analyze the following content:

{combined}

Provide:
1. Common themes
2. Differences
3. Structured summary
"""

    completion = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return completion.choices[0].message.content