from sqlalchemy import ForeignKey, String, Numeric, Date
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Expense(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("store.id"), index=True)
    label: Mapped[str] = mapped_column(String(128))
    amount: Mapped[float] = mapped_column(Numeric(12,2))
    category: Mapped[str] = mapped_column(String(64))
    incurred_at: Mapped[str] = mapped_column(Date)