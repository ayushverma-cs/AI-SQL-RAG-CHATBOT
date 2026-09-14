from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .config import get_settings
from .db import check_database
from .services import add_pdf, answer_question, document_names

settings = get_settings()
app = FastAPI(title="AI SQL RAG Chatbot", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "database": "connected" if check_database() else "unavailable"}


@app.post("/api/chat")
def chat(request: ChatRequest) -> dict:
    return answer_question(request.question)


@app.post("/api/documents")
def upload_document(file: UploadFile = File(...)) -> dict:
    filename = file.filename or ""
    if file.content_type not in {"application/pdf", "application/x-pdf"} and not filename.lower().endswith(".pdf"):
        from fastapi import HTTPException

        raise HTTPException(status_code=415, detail="Only PDF files are supported.")
    return add_pdf(file)


@app.get("/api/documents")
def documents() -> dict:
    return {"documents": document_names}
