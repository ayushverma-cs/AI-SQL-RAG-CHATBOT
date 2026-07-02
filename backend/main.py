from fastapi import FastAPI
from database import engine
from sqlalchemy import text

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to AI SQL RAG Chatbot 🚀"}

@app.get("/employees")
def get_employees():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM employees"))

        employees = []

        for row in result:
            employees.append({
                "id": row.id,
                "name": row.name,
                "department": row.department,
                "salary": row.salary,
                "joining_date": str(row.joining_date)
            })

    return employees