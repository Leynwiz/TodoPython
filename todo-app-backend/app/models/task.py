from sqlalchemy import Boolean
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class TaskORM(Base):
    __tablename__ = "tasks"

    title: Mapped[str]
    completed: Mapped[bool] = mapped_column(Boolean, default=False)