from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Simple Liquibase API", version="1.0.0")

class Employee(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str

@app.get("/api/v1/health")
def health():
    return {"status": "ok"}

@app.get("/api/v1/employees")
def list_employees():
    return [
        {"id": 1, "first_name": "Admin", "last_name": "User", "email": "admin@example.com"}
    ]
