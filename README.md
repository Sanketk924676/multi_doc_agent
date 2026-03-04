# Multi-Document Query & Common Section Summarization Agent

## 📌 Overview

This project implements a Multi-Document Intelligence Agent using a Retrieval-Augmented Generation (RAG) architecture.

The system:

- Accepts multiple documents (PDF, DOCX, TXT)
- Extracts and indexes document content
- Answers user queries strictly based on document context
- Identifies overlapping themes across documents
- Handles missing-topic scenarios without hallucinating information

The solution focuses on scalability, accuracy, traceability, and reliable document-grounded responses.

---

# 🏗️ System Architecture

## High-Level Workflow

User Query  
→ Document Processing  
→ Text Chunking  
→ Embedding Generation  
→ FAISS Vector Store  
→ Similarity Search (Top-K)  
→ LLM Response Generation  
→ Structured Answer  

---

## Architecture Diagram

```
+-------------------+
|     User Query    |
+-------------------+
          |
          v
+-------------------+
| Document Loader   |
| (PDF/DOCX/TXT)    |
+-------------------+
          |
          v
+-------------------+
| Text Chunking     |
+-------------------+
          |
          v
+-------------------------------+
| Embedding Model               |
| sentence-transformers         |
| all-MiniLM-L6-v2              |
+-------------------------------+
          |
          v
+-------------------+
| FAISS Vector DB   |
+-------------------+
          |
          v
+-------------------+
| Similarity Search |
| Top-K Retrieval   |
+-------------------+
          |
          v
+-------------------+
| Groq LLM          |
| Llama 3.1         |
+-------------------+
          |
          v
+-------------------+
| Final Structured  |
| Answer            |
+-------------------+
```

---

# ⚙️ Setup Instructions

## 1️⃣ Clone the Repository

```
git clone <your-repo-link>
cd multi_doc_agent
```

---

## 2️⃣ Create Virtual Environment

### Windows

```
python -m venv venv
venv\Scripts\activate
```



## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Add API Key

Create a `.env` file in the project root directory:

```
GROQ_API_KEY=your_groq_api_key_here
```

⚠ Do not upload `.env` to GitHub.

---

## 5️⃣ Add Test Documents

Place your PDF/DOCX/TXT files inside the project directory.

Example:

```
policy_document_1.pdf
policy_document_2.pdf
```

---

## 6️⃣ Run the Application

```
python app.py
```

You will see:

```
=== Multi-Document Intelligence Agent ===
```

Then enter your queries in the terminal.

---

# 🧠 Design Decisions

## 1️⃣ Retrieval-Augmented Generation (RAG)

Instead of sending entire documents to the LLM, the system:

- Splits documents into manageable chunks
- Converts chunks into vector embeddings
- Stores embeddings in FAISS
- Retrieves only top-K relevant sections
- Sends only relevant context to the LLM

Benefits:

- Improved scalability
- Faster responses
- Reduced hallucination
- Lower API usage
- Context-grounded answers

---

## 2️⃣ Embedding Model Selection

Model used:

sentence-transformers/all-MiniLM-L6-v2

Reasons:

- Lightweight and fast
- Free to use locally
- Strong semantic similarity performance
- Suitable for medium-scale document systems

---

## 3️⃣ Vector Store Choice: FAISS

FAISS was selected because:

- Fast similarity search
- Efficient memory usage
- Production-grade performance
- Simple integration with Python

---

## 4️⃣ LLM Choice: Groq (Llama 3.1)

Reasons:

- Free tier available
- High-speed inference
- OpenAI-compatible API
- Strong summarization capabilities

---

## 5️⃣ Strict Prompt Design

The LLM is explicitly instructed to:

- Use ONLY provided context
- Avoid external knowledge
- Clearly state when topic is missing

This prevents hallucinated responses.

---

# 📌 Assumptions

- Documents are text-based (not scanned images)
- Files are readable and not corrupted
- API key is valid
- System has sufficient RAM for embedding storage
- Internet connection is available for LLM API calls

---

# 🚀 Scalability

The system can handle:

- 20–50 medium-sized documents comfortably
- Hundreds of documents depending on RAM
- Thousands of chunks using FAISS indexing

Since only top-K chunks are sent to the LLM, performance remains stable even as document count increases.

---

# 🛡️ Error Handling

The system handles:

- Missing files
- Unsupported file formats
- Empty documents
- Missing topic queries
- Invalid API key issues

If a topic is not found, the system returns:

"The topic was not found in the uploaded documents."

---

# 📁 Project Structure

```
multi_doc_agent/
│
├── app.py
├── document_processor.py
├── retriever.py
├── requirements.txt
├── README.md
└── .env (excluded from GitHub)
```

---

# 🧪 Example Queries

- Summarize data security requirements
- What is the disaster recovery strategy?
- Compare disaster recovery policies across documents
- Explain blockchain integration

If the topic does not exist in documents, the system correctly responds:

The topic was not found in the uploaded documents.

---

# 🎯 Future Improvements

- Web UI using Streamlit
- Persistent vector storage
- Source citation highlighting
- Docker containerization
- Performance benchmarking
- Automated evaluation metrics

---

# ✅ Submission Contents

The repository includes:

- Source code
- README documentation
- Example test documents
- requirements.txt

The following are excluded:

- venv/
- .env
- __pycache__/

---

# 🎉 Conclusion

This project demonstrates a scalable, production-style multi-document intelligence system using RAG architecture. It ensures:

- Context-grounded answers
- Cross-document summarization
- Controlled hallucination prevention
- Efficient retrieval
- Structured output generation