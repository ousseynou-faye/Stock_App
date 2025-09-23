# backend/app/db/init_admin.py
import os
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db.session import SessionLocal, engine
from app.db.base import Base  # assure l'import des modèles
from app.models.store import Store
from app.models.user import User, UserRole
from app.core.security import hash_password

def ensure_admin(
    email: str | None = None,
    password: str | None = None,
    store_name: str | None = None,
):
    email = email or os.getenv("ADMIN_EMAIL", "ousseynou@boutiques.com")
    password = password or os.getenv("ADMIN_PASSWORD", "faye776")
    store_name = store_name or os.getenv("ADMIN_STORE", "Boutique A")

    # s’assure que les tables existent
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()
    try:
        # Store
        store = db.execute(select(Store).where(Store.name == store_name)).scalar_one_or_none()
        if not store:
            store = Store(name=store_name)
            db.add(store)
            db.flush()

        # User admin
        user = db.execute(select(User).where(User.email == email)).scalar_one_or_none()
        if user:
            print(f"[seed-admin] Admin existe déjà: {email}")
            return

        admin = User(
            email=email,
            password_hash=hash_password(password),
            role=UserRole.admin,
            store_id=store.id,
        )
        db.add(admin)
        db.commit()
        print(f"[seed-admin] Admin créé: {email} (store: {store.name})")
    finally:
        db.close()

if __name__ == "__main__":
    ensure_admin()
