from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

# --- Todo-часть (если нужна) ---
class TaskSchema(BaseModel):
    id: str
    title: str
    completed: bool

class TaskCreateSchema(BaseModel):
    title: str

tasks: list[TaskSchema] = []

@app.get("/tasks")
def read_tasks() -> list[TaskSchema]:
    return tasks

@app.post("/tasks")
def create_task(payload: TaskCreateSchema) -> TaskSchema:
    new_task = TaskSchema(
        **{
            "id": str(uuid4()),
            "title": payload.title,
            "completed": False,
        }
    )
    tasks.append(new_task)
    return new_task

# --- Задание с книгой ---
book = "Не указана"

class BookRequest(BaseModel):
    book: str

@app.get("/better_book")
def get_book():
    return {"message": f"Любимая книга: {book}"}

@app.post("/book")
def set_book(payload: BookRequest):
    global book
    book = payload.book
    return {"message": "Книга обновлена", "book": book}