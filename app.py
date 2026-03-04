import os
from dotenv import load_dotenv
from groq import Groq

from document_processor import extract_text, chunk_text
from retriever import build_vector_store, retrieve

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

client = Groq(api_key=GROQ_API_KEY)


def generate_answer(query, docs):

    if not docs:
        return "The topic was not found in the uploaded documents."

    context = "\n\n".join(
        f"Source: {doc.metadata.get('source')}\n{doc.page_content}"
        for doc in docs
    )

    prompt = f"""
You are a document intelligence assistant.

IMPORTANT:
- Answer ONLY using the provided context.
- Do NOT use outside knowledge.
- If answer not found, say:
  "The topic was not found in the uploaded documents."

Context:
{context}

Question:
{query}

Provide a clear, structured answer.
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return completion.choices[0].message.content


def process_documents(paths):

    all_chunks = []
    metadata = []

    for path in paths:

        if not os.path.exists(path):
            print(f"Warning: {path} not found.")
            continue

        text = extract_text(path)

        if not text.strip():
            continue

        chunks = chunk_text(text)

        for chunk in chunks:
            all_chunks.append(chunk)
            metadata.append({"source": os.path.basename(path)})

    if not all_chunks:
        raise ValueError("No valid content found in uploaded documents.")

    print(f"Indexed {len(all_chunks)} chunks.")
    return build_vector_store(all_chunks, metadata)


def query_system(query, vectorstore):

    docs = retrieve(query, vectorstore)

    if not docs:
        return "The topic was not found in the uploaded documents."

    return generate_answer(query, docs)


if __name__ == "__main__":

    print("\n=== Multi-Document Intelligence Agent (Groq Version) ===\n")

    # Add your document paths here
    paths = [
    r"C:\Users\ASUS\Downloads\policy_document_1.pdf",
    r"C:\Users\ASUS\Downloads\policy_document_2.pdf"
]

    print("Processing documents...")
    vectorstore = process_documents(paths)
    print("Documents indexed.\n")

    while True:
        query = input("Ask a question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        answer = query_system(query, vectorstore)

        print("\nANSWER:")
        print(answer)
        print("\n----------------------------\n")