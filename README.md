<<<<<<< HEAD
# 🤖 AI SQL RAG Chatbot

An AI-powered chatbot that answers natural language questions by combining **SQL databases** and **Retrieval-Augmented Generation (RAG)**. The chatbot converts English questions into SQL queries, retrieves information from documents using RAG, and generates intelligent responses using **Google Gemini**.

---

## 🚀 Features

- 💬 Chat with your database using natural language
- 🗄️ Natural Language → SQL conversion using Gemini
- 📄 PDF-based Question Answering using RAG
- 🔍 Vector Search with FAISS
- ⚡ FastAPI backend
- 🎨 React frontend (In Progress)
- 🛢️ MySQL database integration
- 🧠 Prompt Engineering for accurate SQL generation
- 🔒 Environment variable support using `.env`

---

## 🛠️ Tech Stack

### Frontend
- React.js

### Backend
- Python
- FastAPI

### Database
- MySQL

### AI
- Google Gemini API

### RAG
- LangChain
- FAISS
- Sentence Transformers
- PyPDF

---
---

## 🏗️ Project Workflow

```text
                User
                  │
                  ▼
          React Chat Interface
                  │
                  ▼
             FastAPI Backend
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
   SQL Database         RAG Pipeline
     (MySQL)         (PDF + FAISS)
        │                   │
        └─────────┬─────────┘
                  ▼
            Google Gemini
                  │
                  ▼
            Final Response
```

---

## 📌 How It Works

1. User asks a question in natural language.
2. The backend determines whether the answer requires:
   - SQL Database
   - RAG (Documents)
   - Both
3. Gemini generates SQL queries when required.
4. SQL is executed on MySQL.
5. RAG retrieves relevant document chunks.
6. Gemini combines all information into a final answer.

---
=======
# AI SQL RAG Chatbot

A beginner-friendly chatbot that answers questions from a MySQL company database, uploaded PDFs, or both. Gemini handles routing, SQL generation, and natural-language responses. FAISS provides local vector retrieval for documents.

## Features

- Natural-language questions over `company_db`
- Read-only SQL generation and execution
- PDF upload, text extraction, chunking, Gemini embeddings, and FAISS retrieval
- Intelligent `SQL`, `RAG`, or `BOTH` source classification
- FastAPI endpoints for chat, documents, and health
- React + Vite ChatGPT-style interface with source badges
- Secrets loaded from `.env`

## Architecture

The React client sends questions and PDFs to FastAPI. The router classifies each question. SQL requests use Gemini to generate a safe `SELECT` query, execute it through SQLAlchemy against MySQL, and summarize the rows. RAG requests retrieve relevant PDF chunks from FAISS and ask Gemini to answer from that context. `BOTH` runs both paths and combines the answers.

## Project structure

```text
backend/
  app/{main.py, config.py, db.py, services.py}
  requirements.txt
frontend/
  src/{App.jsx, main.jsx, styles.css}
  package.json
database/schema.sql
.env.example
.gitignore
README.md
```

## Tech stack

Python, FastAPI, SQLAlchemy, MySQL, Google Gemini, LangChain, FAISS, React, Vite, and Lucide React.

## Database schema

`database/schema.sql` creates `company_db` and the `departments`, `employees`, `customers`, `products`, `orders`, and `order_items` tables with relationships and sample data.

## Setup

### 1. Database

Create a MySQL database and load the schema:

```bash
mysql -u root -p < database/schema.sql
```

### 2. Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` with your Gemini API key and MySQL credentials. Start FastAPI:

```bash
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## API

- `GET /api/health` checks API and MySQL availability.
- `POST /api/chat` accepts `{ "question": "How many customers do we have?" }`.
- `POST /api/documents` accepts a multipart PDF field named `file`.
- `GET /api/documents` lists PDFs uploaded during the current backend process.

## What to test

1. Run the health endpoint and verify MySQL is connected.
2. Ask a database question such as “Which products are low in stock?” and check the `SQL` badge.
3. Upload a PDF, ask about its contents, and check the `RAG` badge.
4. Ask a question that combines a company fact with the uploaded document and check `BOTH`.
5. Try a non-PDF upload and verify it is rejected.
6. Confirm `.env` and uploaded files are ignored by Git.
>>>>>>> 5cf530e (Fix PDF ingestion and stabilize app setup)
