from sqlalchemy import ForeignKey, String, Numeric, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class StockMove(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"), index=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)
    qty_change: Mapped[float] = mapped_column(Numeric(12,3))
    reason: Mapped[str] = mapped_column(String(64))  # sale, purchase, adjust, inventory
    ref_type: Mapped[str] = mapped_column(String(32))
    ref_id: Mapped[int | None]
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())