from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers.book import router as book_router
from app.api.routers.category import router as category_router
from app.api.routers.task import router as task_router
from app.db.session import engine
from app.models.base import Base
from app.models.category import CategoryORM
from app.models.task import TaskORM


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(task_router)
app.include_router(category_router)
app.include_router(book_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)