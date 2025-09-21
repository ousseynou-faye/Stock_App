from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

class Category(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)

    products = relationship("Product", back_populates="category")