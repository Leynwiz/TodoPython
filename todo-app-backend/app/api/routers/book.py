from fastapi import APIRouter

from app.schemas.task import BookRequest

router = APIRouter(prefix="/book")

book = "Не указана"


@router.get("")
def get_book():
    return {"message": f"Любимая книга: {book}"}


@router.post("")
def set_book(payload: BookRequest):
    global book
    book = payload.book
    return {"message": "Книга обновлена", "book": book}