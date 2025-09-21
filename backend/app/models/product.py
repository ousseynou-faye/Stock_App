from sqlalchemy import String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

class Product(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)

    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"))
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)

    unit_price: Mapped[float] = mapped_column(Numeric(12,2))
    cost_price: Mapped[float] = mapped_column(Numeric(12,2))
    stock_qty: Mapped[float] = mapped_column(Numeric(12,3), default=0)

    category = relationship("Category", back_populates="products")