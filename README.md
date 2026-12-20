<div align="center">

# ⚖️ Nyay Saar

**AI-Powered Legal Document Simplification & RAG Assistant**

Transform dense, jargon-heavy court orders into plain-language structured summaries and ask grounded follow-up questions — with persona-tailored explanations, JWT authentication, and vector-backed conversational memory.

[![GitHub Repo](https://img.shields.io/badge/GitHub-NyaySaar-181717?style=for-the-badge&logo=github)](https://github.com/prashampatel1234/NyaySaar)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python%203.10+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pinecone](https://img.shields.io/badge/Pinecone-Vector%20DB-000000?style=for-the-badge&logo=pinecone&logoColor=white)](https://www.pinecone.io/)
[![Groq](https://img.shields.io/badge/Groq-LLM%20Inference-F55036?style=for-the-badge)](https://groq.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-SQLAlchemy-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)

**[⚡ Quick Start](#-quick-start)** • **[📸 Screenshots](#-screenshots)** • **[🏗️ Architecture](#-architecture--rag-pipeline)** • **[📡 API Reference](#-api-reference)** • **[🐛 Report Bug](https://github.com/prashampatel1234/NyaySaar/issues)** • **[💡 Request Feature](https://github.com/prashampatel1234/NyaySaar/issues)**

</div>

---

## 📌 Overview

**Nyay Saar** (*"Essence of Justice"* in Hindi) bridges the gap between complex Indian court orders and everyday citizens. Instead of expecting users to parse 50–200 page judgments filled with statutory citations and legalese, Nyay Saar extracts the document, indexes it into a vector database, generates a **strictly grounded JSON summary**, and lets users **chat directly with their document**.

> Built as a full-stack LLM & RAG engineering project with real end-to-end authentication, persistent relational storage, hybrid conversational memory, and persona-aware prompting.

---

## 📸 Screenshots

### Live Analysis & Chat Dashboard
![Nyay Saar Dashboard with Supreme Court Judgment Analysis and AI Chat](./frontend/public/dashboard.png)

| Landing Page | How It Works |
| :---: | :---: |
| ![Landing Page](./frontend/public/hero-section.png) | ![How It Works](./frontend/public/how-it-works.png) |

| Upload Flow | Authentication |
| :---: | :---: |
| ![Upload Section](./frontend/public/upload-section.png) | ![Login Page](./frontend/public/login.png) |

---

## ✨ Key Features

- **📄 PDF Upload & Parsing:** Extracts page-level text from uploaded court orders using **PyMuPDF**, cleans whitespace, and splits text into overlapping page-aware chunks with deterministic SHA-256 chunk IDs.
- **🔎 Retrieval-Augmented Generation (RAG):** Embeds chunks with **`intfloat/multilingual-e5-small`** (384-dim) and retrieves relevant context from **Pinecone** using `doc_id` metadata filters.
- **🧾 Structured Legal Summaries:** Uses **Groq-hosted LLMs** (`openai/gpt-oss-20b`) with strictly grounded prompts to return structured JSON (`title`, `court`, `date`, `caseType`, `verdict`, `verdictType`, `summary`, `keyPoints`, `importantParties`, `legalSections`, `confidence`) with graceful fallback if parsing fails.
- **💬 Multi-Turn Chat with Hybrid Memory:** Combines **short-term memory** (last 5 turns in RAM) and **long-term vector memory** (Pinecone `chat-memory` namespace), scoped per **`user_id:doc_id`**.
- **🎭 Persona-Based Explanations:** Tailors Q&A tone and depth for **General Public** (`citizen`), **Journalist** (`journalist`), and **Legal Professional** (`legal`).
- **🔐 JWT Authentication & Database:** Secure signup/login with **`bcrypt`** password hashing, **JWT Bearer tokens**, and **PostgreSQL (Neon)** via **SQLAlchemy**, guarding `/auth/me`, `/api/upload`, `/api/summary`, and `/api/chat`.

---

## 🏗️ Architecture & RAG Pipeline

```mermaid
flowchart LR
    UI["React + Vite + Tailwind UI"] -->|"JWT Bearer + REST"| API["FastAPI Backend"]
    API --> AUTH["PostgreSQL (Users / Auth)"]
    API --> PDF["PyMuPDF Text Extraction"]
    PDF --> CHUNK["Page-Aware Chunking"]
    CHUNK --> EMB["multilingual-e5-small (384-dim)"]
    EMB --> PC["Pinecone Vector DB"]
    PC -->|"Top-K Chunks"| GEN["Grounded Prompt + Persona"]
    PC -.->|"chat-memory namespace"| GEN
    MEM["Short-Term Memory (Last 5 Turns)"] --> GEN
    GEN --> GROQ["Groq LLM (openai/gpt-oss-20b)"]
    GROQ --> API
```

### How Conversational Memory Works

| Layer | Storage | Purpose |
| --- | --- | --- |
| **Short-Term Memory** | In-memory dict (`chat_memory[session_id]`) | Injects the last **5 Q&A turns** into the prompt so follow-ups like *"What did they argue?"* resolve naturally. |
| **Long-Term Memory** | Pinecone (`"chat-memory"` namespace) | Embeds past Q&As (`len(query) > 20`) and retrieves the **top 3 semantically relevant** earlier exchanges — even outside the 5-turn window or after server restarts. |

Both layers are isolated using `session_id = f"{current_user.id}:{doc_id}"`, so each user's memory stays private per document.

---

## 🎭 Persona Modes

| Persona | API Key | Response Style |
| --- | --- | --- |
| **General Public** | `citizen` | Plain, everyday language without legal jargon, focusing on practical impact. |
| **Journalist** | `journalist` | Concise facts, dates, parties, rulings, and quotable takeaways. |
| **Legal Professional** | `legal` | Precise, structured legal analysis citing relevant sections and court reasoning. |

---

## 🛠️ Tech Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | React 19, Vite 8, Tailwind CSS 3, React Router 7, Axios, Framer Motion, Lucide React, Radix UI |
| **Backend** | Python 3.10+, FastAPI, Uvicorn, Pydantic Settings, SQLAlchemy, psycopg2 |
| **Database** | PostgreSQL (tested with Neon), Pinecone (384-dim cosine dense vector index) |
| **AI / RAG** | Groq API (`openai/gpt-oss-20b`), Sentence-Transformers (`intfloat/multilingual-e5-small`), PyMuPDF |
| **Security** | JWT (`python-jose`), `bcrypt` password hashing, CORS origin allowlisting |

---

## ⚡ Quick Start

> **Prerequisites**
> - [Python](https://www.python.org/) 3.10+
> - [Node.js](https://nodejs.org/) 18+ (LTS recommended)
> - A **PostgreSQL** database URL (local or free hosted tier like [Neon](https://neon.tech/) / [Supabase](https://supabase.com/))
> - API keys from [Groq Console](https://console.groq.com/) and [Pinecone](https://app.pinecone.io/)
>   - **Important:** Create a **standard dense vector index** in Pinecone with **dimension `384`** and **metric `cosine`** *(do **not** use a document-schema integrated-embedding index, as the app uses custom `multilingual-e5-small` vectors and `doc_id` metadata filters).*

### 1. Clone the Repository

```bash
git clone https://github.com/prashampatel1234/NyaySaar.git
cd NyaySaar
```

### 2. Configure Environment Variables

Copy values from [`.env.example`](https://github.com/prashampatel1234/NyaySaar/blob/main/.env.example) into two files:

**`backend/.env`**
```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

HF_MODEL_NAME=intfloat/multilingual-e5-small

PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=your_384_dim_index_name

DATABASE_URL=postgresql://user:password@host:5432/nyaysaar

JWT_SECRET_KEY=replace_with_a_long_random_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

APP_ENV=development
PORT=8000
ALLOWED_ORIGINS=http://localhost:5173
```

**`frontend/.env`**
```env
VITE_API_BASE_URL=http://localhost:8000
```

### 3. Run the Backend

```bash
cd backend
python -m venv .venv

# Activate virtual environment:
.venv\Scripts\activate          # Windows (PowerShell)
source .venv/bin/activate       # macOS / Linux

python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

- API base URL: `http://localhost:8000`
- Interactive Swagger docs: `http://localhost:8000/docs`
- Database tables (`users`) are created automatically on startup.
- On the first upload/query, `intfloat/multilingual-e5-small` (~470 MB) is downloaded and cached locally from Hugging Face.

### 4. Run the Frontend

Open a **new terminal** (keep the backend running):

```bash
cd frontend
npm install
npm run dev
```

- App URL: **`http://localhost:5173`**
- Sign up → Log in → Go to **`/dashboard`** → Upload a court order PDF → View structured summary & chat with the document.

---

## 📡 API Reference

All `/api/*` endpoints and `/auth/me` require an `Authorization: Bearer <access_token>` header.

| Method | Endpoint | Auth | Description |
| --- | --- | :---: | --- |
| `GET` | `/` | No | Health check returning API status and environment |
| `POST` | `/auth/signup` | No | Register a new user (`name`, `email`, `password`) |
| `POST` | `/auth/login` | No | Authenticate and receive a JWT access token |
| `GET` | `/auth/me` | Yes | Fetch the currently authenticated user profile |
| `POST` | `/api/upload` | Yes | Upload a `.pdf` (`multipart/form-data`), extract/chunk text, and upsert embeddings to Pinecone |
| `POST` | `/api/summary` | Yes | Generate structured JSON summary (`{"doc_id": "..."}`) using top-12 retrieved chunks |
| `POST` | `/api/chat` | Yes | Persona-aware RAG Q&A with hybrid memory (`{"question": "...", "persona": "citizen", "doc_id": "..."}`) |

---

## 📁 Project Structure

```text
NyaySaar/
├── backend/
│   ├── main.py                      # FastAPI entry point, CORS, lifespan DB init
│   ├── requirements.txt             # Python dependencies
│   ├── test.py                      # Quick database connectivity test
│   └── app/
│       ├── api/                     # Route handlers (auth, upload, summary, chat)
│       ├── auth/                    # JWT Bearer guard (get_current_user)
│       ├── config/                  # Settings, SQLAlchemy engine, bcrypt/JWT security
│       ├── models/                  # ORM & Pydantic models (User, request/response)
│       ├── rag/                     # Extraction, chunking, embeddings, retrieval, memory, generation
│       ├── schemas/                 # Auth, token, and user schemas
│       ├── services/                # Auth service, Groq client, Pinecone client, storage
│       └── utils/                   # Logger utility
│
├── frontend/
│   ├── public/                      # Screenshots and static assets
│   └── src/
│       ├── api/                     # Axios client + endpoint helpers
│       ├── components/              # Navbar, Sidebar, UploadCard, AnalysisPanel, ChatPanel, landing sections
│       ├── pages/                   # Dashboard, Login, Signup
│       ├── AuthContext.jsx          # Session and token management
│       └── App.jsx                  # Routing & protected routes
│
├── .env.example                     # Root environment variable template
└── README.md
```

---

## 🛠️ Troubleshooting

| Issue | Fix |
| --- | --- |
| `PineconeValueError: Index.upsert() is a keyword-only method` | Upgrade/keep `upsert(vectors=...)` as already configured in `embedding_store.py` (Pinecone SDK v11+). |
| `400 This index has a document schema` | Recreate your Pinecone index as a **standard 384-dim cosine dense vector index** (not an integrated document schema index). |
| `ModuleNotFoundError: No module named 'psycopg'` | `database.py` automatically normalizes `postgresql://` → `postgresql+psycopg2://` so SQLAlchemy 2.1 uses `psycopg2-binary`. |
| Groq model not found error | Set `GROQ_MODEL` in `backend/.env` to an active model on your Groq account (e.g. `openai/gpt-oss-20b` or `qwen/qwen3.8-27b`). |
| `Network Error` / CORS blocked in browser | Ensure `ALLOWED_ORIGINS=http://localhost:5173` in `backend/.env` and `VITE_API_BASE_URL=http://localhost:8000` in `frontend/.env`. |
| `pip.exe` blocked on Windows | Run `python -m pip ...` instead of `pip ...`. |
| `401` / `403` when uploading from landing page | Log in first — `/api/upload`, `/api/summary`, and `/api/chat` require a valid JWT token. |

---

## 📬 Author & Links

- **GitHub Repository:** [github.com/prashampatel1234/NyaySaar](https://github.com/prashampatel1234/NyaySaar)
- **Issues & Feedback:** [Open an Issue](https://github.com/prashampatel1234/NyaySaar/issues)
- **Author:** [Prasham Patel](https://github.com/prashampatel1234)

<div align="center">

⭐ If you find this project helpful, consider giving the repo a star on [GitHub](https://github.com/prashampatel1234/NyaySaar)!

</div>
