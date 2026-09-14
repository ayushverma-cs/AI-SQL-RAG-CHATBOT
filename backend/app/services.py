import re
from pathlib import Path

from fastapi import HTTPException, UploadFile
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings
from .db import run_read_only_query

settings = get_settings()

SCHEMA_DESCRIPTION = """
Database: company_db
Tables:
- departments(id, name, location)
- employees(id, first_name, last_name, email, department_id, job_title, salary, hire_date)
- customers(id, first_name, last_name, email, phone, city, created_at)
- products(id, name, category, price, stock_quantity, supplier)
- orders(id, customer_id, employee_id, order_date, status, total_amount)
- order_items(id, order_id, product_id, quantity, unit_price)
Relationships: employees.department_id -> departments.id; orders.customer_id -> customers.id;
orders.employee_id -> employees.id; order_items.order_id -> orders.id; order_items.product_id -> products.id.
"""

model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.1, google_api_key=settings.google_api_key)
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=settings.google_api_key)
vector_store: FAISS | None = None
document_names: list[str] = []


def _text(response) -> str:
    content = response.content if hasattr(response, "content") else response
    if isinstance(content, list):
        return "".join(part.get("text", "") if isinstance(part, dict) else str(part) for part in content)
    return str(content)


def route_question(question: str) -> str:
    prompt = f"""Classify this user question as exactly one word: SQL, RAG, or BOTH.
SQL means company database facts, customers, products, orders, employees, or departments.
RAG means information expected from uploaded PDF documents.
BOTH means it clearly needs both sources.
Question: {question}
Answer with only SQL, RAG, or BOTH."""
    try:
        route = _text(model.invoke(prompt)).strip().upper()
        if route in {"SQL", "RAG", "BOTH"}:
            return route
    except Exception:
        pass
    sql_terms = ("customer", "product", "order", "employee", "department", "salary", "stock")
    has_sql = any(term in question.lower() for term in sql_terms)
    return "SQL" if has_sql else "RAG"


def generate_sql(question: str) -> str:
    prompt = f"""You generate safe MySQL read-only queries.
{SCHEMA_DESCRIPTION}
Write one SQL query for this question: {question}
Return only the SQL query. Never use INSERT, UPDATE, DELETE, DROP, ALTER, TRUNCATE, or multiple statements."""
    query = _text(model.invoke(prompt)).strip()
    query = re.sub(r"^```(?:sql)?\s*|\s*```$", "", query, flags=re.IGNORECASE).strip()
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE) or ";" in query.rstrip(";"):
        raise HTTPException(status_code=400, detail="The generated request was not a safe read-only query.")
    return query


def answer_from_sql(question: str) -> tuple[str, str]:
    query = generate_sql(question)
    try:
        rows = run_read_only_query(query)
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=502, detail=f"Database query failed: {exc}") from exc
    prompt = f"Answer the user's question using only these database results. Be concise and mention when no rows were found.\nQuestion: {question}\nResults: {rows}"
    return _text(model.invoke(prompt)), query


def add_pdf(upload: UploadFile) -> dict:
    global vector_store
    upload_path = Path(settings.upload_dir)
    upload_path.mkdir(parents=True, exist_ok=True)
    filename = Path(upload.filename or "document.pdf").name
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=415, detail="Only PDF files are supported.")
    destination = upload_path / filename
    with destination.open("wb") as file:
        file.write(upload.file.read())
    try:
        pages = PyPDFLoader(str(destination)).load()
    except Exception as exc:
        raise HTTPException(status_code=422, detail="The uploaded file could not be read as a PDF.") from exc
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150).split_documents(pages)
    if not chunks:
        raise HTTPException(status_code=422, detail="The PDF does not contain extractable text.")
    if vector_store is None:
        vector_store = FAISS.from_documents(chunks, embeddings)
    else:
        vector_store.add_documents(chunks)
    if destination.name not in document_names:
        document_names.append(destination.name)
    return {"filename": destination.name, "pages": len(pages), "chunks": len(chunks)}


def answer_from_rag(question: str) -> str:
    if vector_store is None:
        raise HTTPException(status_code=400, detail="Upload a PDF before asking document questions.")
    documents = vector_store.similarity_search(question, k=4)
    context = "\n\n".join(document.page_content for document in documents)
    prompt = f"Answer using only this document context. If it does not contain the answer, say so.\nQuestion: {question}\nContext:\n{context}"
    return _text(model.invoke(prompt))


def answer_question(question: str) -> dict:
    route = route_question(question)
    sql_query = None
    if route == "SQL":
        answer, sql_query = answer_from_sql(question)
    elif route == "RAG":
        answer = answer_from_rag(question)
    else:
        sql_answer, sql_query = answer_from_sql(question)
        rag_answer = answer_from_rag(question)
        answer = _text(model.invoke(f"Combine these two answers into one clear response to '{question}'.\nDatabase answer: {sql_answer}\nDocument answer: {rag_answer}"))
    return {"answer": answer, "source": route, "sql": sql_query}
