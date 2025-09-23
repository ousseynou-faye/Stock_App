# backend/app/db/base.py
from sqlalchemy.orm import DeclarativeBase, declared_attr
from sqlalchemy import MetaData

convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}
metadata = MetaData(naming_convention=convention)

class Base(DeclarativeBase):
    metadata = metadata

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return cls.__name__.lower()


# ⚠️ IMPORTANT : on importe TOUS les modèles après la déclaration de Base,
# afin que Base.metadata connaisse toutes les tables avant create_all().
# Même si certains ne sont pas encore utilisés, on les référence ici
# pour éviter les erreurs d’ordre de création (FK).

# Si tous ces modules existent déjà dans ton projet :
try:
    from app.models.store import Store            # noqa: F401
    from app.models.user import User              # noqa: F401
    from app.models.category import Category      # noqa: F401
    from app.models.product import Product        # noqa: F401
    from app.models.stock_move import StockMove   # noqa: F401
    from app.models.sale import Sale, SaleItem    # noqa: F401
    from app.models.adjustment import Adjustment  # noqa: F401
    from app.models.inventory import (            # noqa: F401
        InventoryCount, InventoryCountItem
    )
    from app.models.expense import Expense        # noqa: F401
    from app.models.audit import AuditLog         # noqa: F401
except Exception:
    # Laisse passer si certains modules n’existent pas encore dans ton MVP,
    # mais idéalement ajoute-les dès que prêts.
    pass
