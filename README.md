# Website-Based AI Chatbot Using Embeddings

## 🔍 Project Overview
This project is an AI-powered website chatbot that allows users to input a website URL, crawl and extract its content, generate embeddings, store them in a vector database, and ask questions strictly based on the website’s information.

The chatbot ensures **zero hallucination** by generating answers **only from retrieved website content**. If the answer is not present, it responds exactly with:

> “The answer is not available on the provided website.”

This project was built **without using LangChain**, focusing on core NLP, embeddings, and retrieval concepts.

---

## 🏗 Architecture Explanation


---

## 🧠 Key Features
- Website crawling and text extraction
- Noise removal (header, footer, nav, ads)
- Configurable text chunking
- Persistent vector storage using FAISS
- Context-aware question answering
- Short-term session-based memory
- Streamlit-based chat interface

---

## ⚙️ Tech Stack Used

| Component | Technology |
|--------|------------|
| UI | Streamlit |
| Web Scraping | Requests, BeautifulSoup |
| Embeddings | SentenceTransformers (`all-MiniLM-L6-v2`) |
| Vector Database | FAISS |
| LLM | OpenAI (GPT-4o-mini) |
| Memory | Python session state |
| Environment | Python 3.10+ |

---

## 🤖 LLM Model Choice
**GPT-4o-mini** was selected because:
- Fast response time
- Cost-efficient
- Strong instruction-following
- Reliable for retrieval-augmented generation

---

## 📌 Embedding Strategy
- Website content is split into overlapping chunks
- Each chunk is converted into a dense vector
- Similarity search retrieves top-k relevant chunks
- Only retrieved chunks are used as LLM context

---

## 🗄 Vector Database Choice
**FAISS** was chosen because:
- Lightweight and fast
- No external server required
- Ideal for local and small-scale deployments
- Supports persistent storage

---

## 🧠 Hallucination Prevention
Hallucinations are prevented using:
- Strict similarity-based retrieval
- Explicit prompt instruction to avoid external knowledge
- Mandatory fallback response if answer is unavailable

---

## 🖥 User Interface
- Enter website URL
- Index website content
- Ask questions in chat format
- View contextual answers clearly

---

## 🚀 Setup Instructions (Local)

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/website-chatbot.git
cd website-chatbot
