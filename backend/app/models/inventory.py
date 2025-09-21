from sqlalchemy import ForeignKey, String, Numeric, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class InventoryCount(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)
    counted_by: Mapped[int] = mapped_column(ForeignKey("user.id"))
    status: Mapped[str] = mapped_column(String(32), default="open")  # open/closed
    started_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    closed_at: Mapped[str | None]

class InventoryCountItem(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    inventory_count_id: Mapped[int] = mapped_column(ForeignKey("inventorycount.id"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"), index=True)
    counted_qty: Mapped[float] = mapped_column(Numeric(12,3))
    system_qty: Mapped[float] = mapped_column(Numeric(12,3))
    diff: Mapped[float] = mapped_column(Numeric(12,3))