from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

from settings import Base


class InvalidToken(Base):
    """
    Table to store invalid tokens
    """

    __tablename__ = "invalid_tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    token: Mapped[str] = mapped_column(String(1024), unique=True)
