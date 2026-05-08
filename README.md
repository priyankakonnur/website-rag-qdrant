# 🚀 Website Q&A RAG System using Qdrant + Ollama

A Retrieval-Augmented Generation (RAG) based Question Answering System built using:

- Python
- Ollama
- Qdrant
- LangChain
- BeautifulSoup

This project scrapes website content, converts it into embeddings, stores vectors in Qdrant, retrieves Top-K relevant chunks, and generates answers using an LLM.

---

# 📌 Features

✅ Website Scraping  
✅ Text Cleaning  
✅ Recursive + Sliding Window Chunking  
✅ Embedding Generation using Ollama  
✅ Vector Storage using Qdrant  
✅ Semantic Search  
✅ Top-K Retrieval  
✅ Answer Generation using Llama3  
✅ Modular Senior-Level Project Structure

---

# 📌 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Ollama | Local LLM + Embeddings |
| Qdrant | Vector Database |
| LangChain | Chunking |
| BeautifulSoup | Web Scraping |

---

# 📌 Project Architecture

```text
Website
   ↓
Web Scraper
   ↓
Clean Text
   ↓
Chunking
   ↓
Embeddings
   ↓
Qdrant Vector DB
   ↓
User Query
   ↓
Semantic Retrieval
   ↓
LLM
   ↓
Final Answer
```

---

# 📁 Project Structure

```text
website-rag-qdrant/
│
├── app/
│   ├── ingestion/
│   │   ├── scraper.py
│   │   ├── cleaner.py
│   │   ├── chunker.py
│   │   └── embedder.py
│   │
│   ├── database/
│   │   └── qdrant_manager.py
│   │
│   ├── retrieval/
│   │   └── retriever.py
│   │
│   ├── llm/
│   │   └── generator.py
│   │
│   ├── pipeline/
│   │   ├── ingest_pipeline.py
│   │   └── rag_pipeline.py
│   │
│   ├── utils/
│   │   └── config_loader.py
│   │
│   └── main.py
│
├── config/
│   └── config.yaml
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📌 Installation

## 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd website-rag-qdrant
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

# 📌 Install Ollama

Download Ollama:

https://ollama.com

Pull models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Run Ollama:

```bash
ollama serve
```

---

# 📌 Run Qdrant

Using Docker:

```bash
docker run -p 6333:6333 qdrant/qdrant
```

Dashboard:

```text
http://localhost:6333/dashboard
```

---

# 📌 Configuration

Update:

```text
config/config.yaml
```

```yaml
website:
  url: "https://www.geeksforgeeks.org/python/python-programming-language-tutorial/"

qdrant:
  host: "localhost"
  port: 6333
  collection_name: "gfg_python"

ollama:
  llm_model: "llama3.2:3b"
  embedding_model: "nomic-embed-text"

retrieval:
  top_k: 5

chunking:
  chunk_size: 500
  chunk_overlap: 100
```

---

# 📌 Run Project

```bash
python -m app.main
```

---

# 📌 Example Questions

```text
What is Python?

Who developed Python?

Explain Python features.

What are Python libraries?
```

---

# 📌 Chunking Strategy

This project uses:

✅ Recursive Chunking  
✅ Sliding Window Chunking

Using:

```python
RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
```

---

# 📌 Embedding Model

Using Ollama embedding model:

```text
nomic-embed-text
```

---

# 📌 LLM Model

Using:

```text
llama3.2:3b
```

---

# 📌 Retrieval Flow

```text
User Query
   ↓
Query Embedding
   ↓
Qdrant Similarity Search
   ↓
Top 5 Relevant Chunks
   ↓
LLM Answer Generation
```

---

# 📌 Future Improvements

- FastAPI APIs
- Streamlit UI
- Hybrid Search
- Multi-Website Support
- PDF Support
- Reranking Models
- Conversation Memory
- Docker Compose
- Kubernetes Deployment

---

# 📌 Author

Priyanka Konnur

---

# ⭐ If You Like This Project

Star the repository on GitHub ⭐