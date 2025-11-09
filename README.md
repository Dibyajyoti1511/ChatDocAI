

# 🧠 ChatDoc AI — Intelligent Document Q&A System

*A Full-Stack Generative AI App built with LangChain, FAISS, FastAPI, and React*

---

## 🚀 Overview

**ChatDoc AI** allows users to **upload any PDF document and ask context-aware questions** about its content.
It uses a **Retrieval-Augmented Generation (RAG)** pipeline powered by **LangChain** and **FAISS** to extract relevant document chunks and generate precise answers using **OpenAI GPT** or a **local FLAN-T5 model**.

This project demonstrates full-stack AI system design — from **data preprocessing** and **vector storage** to **LLM inference** and **frontend integration**.

---

## ⚙️ Tech Stack

### 🧩 Backend

* **FastAPI** — high-performance API framework
* **LangChain** — RetrievalQA pipeline management
* **FAISS** — local vector similarity search
* **Sentence Transformers** — document embeddings
* **Transformers (Flan-T5)** — local fallback generator
* **OpenAI API** (optional) — GPT-based response generation

### 💻 Frontend

* **React.js** (with Axios)
* Clean UI for uploading documents and chatting with AI

### 🐳 Deployment

* **Docker + Docker Compose** for unified backend/frontend setup
* **.env** support for API keys & model configuration

---

## 🗂️ Project Structure

```
ChatDocAI/
├── backend/
│   ├── app_langchain.py          # FastAPI backend
│   ├── chains.py                 # LangChain pipeline setup
│   ├── utils.py                  # PDF processing & chunking
│   ├── requirements-langchain.txt
│   ├── Dockerfile
│   └── indices/                  # Saved FAISS vectorstores
├── frontend/
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.js
│       ├── index.js
│       ├── components/
│       │   ├── UploadForm.js
│       │   └── ChatPanel.js
│       └── styles.css
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 🔧 Setup Instructions

### 1️⃣ Prerequisites

* Docker & Docker Compose installed
* (Optional) OpenAI API key for GPT responses

---

### 2️⃣ Environment Setup

Create a `.env` file in the root directory (copy from `.env.example`):

```bash
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
EMBED_MODEL=all-MiniLM-L6-v2
FALLBACK_GEN_MODEL=google/flan-t5-small
```

---

### 3️⃣ Run with Docker

```bash
docker compose up --build
```

After build:

* Frontend → [http://localhost:3000](http://localhost:3000)
* Backend health check → [http://localhost:8000/health](http://localhost:8000/health)

---

## 💬 How It Works

1. **Upload PDF** → Extracts text via `pdfplumber`
2. **Chunk & Embed** → Splits into overlapping chunks and embeds via Sentence Transformers
3. **Store in FAISS** → Vector similarity search database
4. **Ask Question** → Retrieves relevant chunks, passes them to LLM
5. **Generate Answer** → LLM (OpenAI GPT or local Flan-T5) synthesizes final response
6. **Display** → React UI shows answers + retrieved source snippets

---

## 🧩 API Endpoints

| Endpoint      | Method | Description                                      |
| ------------- | ------ | ------------------------------------------------ |
| `/upload_pdf` | POST   | Uploads PDF, builds embeddings, returns `doc_id` |
| `/query`      | POST   | Query document with question & `doc_id`          |
| `/health`     | GET    | Checks server & model status                     |

---

## 🖼️ UI Preview



```
📤 Upload PDF → 🧠 Ask Questions → 💬 Get Contextual Answers
```

---

## 🧠 Example Questions

After uploading a research paper PDF:

> **Q:** What is the main objective of this paper?
> **A:** The paper focuses on improving the ESRGAN architecture for high-resolution image restoration.

> **Q:** What dataset was used for training?
> **A:** The model was trained on the DIV2K dataset for image super-resolution tasks.

---

## 🧰 Troubleshooting

| Issue                    | Fix                                                  |
| ------------------------ | ---------------------------------------------------- |
| `faiss` fails to install | Use `faiss-cpu` or install via conda.                |
| Very slow answers        | Use `OPENAI_API_KEY` instead of local FLAN-T5 model. |
| 404 on `/query`          | Upload a PDF first to get valid `doc_id`.            |
| CORS error               | Already handled in FastAPI via `CORSMiddleware`.     |

---

## ☁️ Deployment Tips

* Deploy backend on **Render** or **Railway** using Dockerfile.
* Deploy frontend on **Vercel** or **Render Static Sites**.
* Store embeddings on managed vector DBs like **Pinecone** or **Weaviate** for scalability.

---

## 📜 License

MIT License © 2025 Dibyajyoti Bhattacharjee

---

## 👨‍💻 Author

**Dibyajyoti Bhattacharjee**

* 📧 [db8364@srmist.edu.in](mailto:db8364@srmist.edu.in)
* 🎓 SRM Institute of Science and Technology
* 💼 Aspiring SDE / AI Engineer
* 🧠 Projects: SmartVision, SentimentSense, ChatDoc AI





