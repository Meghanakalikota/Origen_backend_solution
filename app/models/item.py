from sqlalchemy import String, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), index=True)
    description: Mapped[str | None] = mapped_column(String(2000), default=None)
    created_at: Mapped[str] = mapped_column(default=func.now(), server_default=func.now())
    updated_at: Mapped[str] = mapped_column(default=func.now(), onupdate=func.now(), server_default=func.now())
