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
