from sqlalchemy import ForeignKey, Numeric, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

class Sale(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)
    cashier_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    total: Mapped[float] = mapped_column(Numeric(12,2))
    discount: Mapped[float] = mapped_column(Numeric(12,2), default=0)
    tax: Mapped[float] = mapped_column(Numeric(12,2), default=0)
    profit: Mapped[float] = mapped_column(Numeric(12,2), default=0)
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())

    items = relationship("SaleItem", back_populates="sale", cascade="all, delete-orphan")

class SaleItem(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    sale_id: Mapped[int] = mapped_column(ForeignKey("sale.id"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"), index=True)
    qty: Mapped[float]
    unit_price: Mapped[float] = mapped_column(Numeric(12,2))
    cost: Mapped[float] = mapped_column(Numeric(12,2))
    subtotal: Mapped[float] = mapped_column(Numeric(12,2))
    profit: Mapped[float] = mapped_column(Numeric(12,2))

    sale = relationship("Sale", back_populates="items")