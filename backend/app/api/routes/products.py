from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_token, require_role
from app.models.user import UserRole
from app.models.product import Product
from app.models.audit import AuditLog
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductOut, dependencies=[Depends(require_role(UserRole.admin, UserRole.manager))])
def create_product(payload: ProductCreate, db: Session = Depends(get_db), td=Depends(get_current_token)):
    if payload.store_id != td.store_id and td.role != UserRole.admin:
        raise HTTPException(403, "Cross-store write forbidden")
    p = Product(**payload.model_dump())
    db.add(p); db.flush()
    db.add(AuditLog(store_id=td.store_id, user_id=None, action="create", entity="product", entity_id=p.id, before=None, after=p.__dict__))
    db.commit(); db.refresh(p)
    return p

@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db), td=Depends(get_current_token)):
    return db.query(Product).filter(Product.store_id == td.store_id).all()

@router.patch("/{pid}", response_model=ProductOut, dependencies=[Depends(require_role(UserRole.admin, UserRole.manager))])
def update_product(pid: int, payload: ProductUpdate, db: Session = Depends(get_db), td=Depends(get_current_token)):
    p = db.get(Product, pid)
    if not p or p.store_id != td.store_id:
        raise HTTPException(404, "Not found")
    before = p.__dict__.copy()
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(p, k, v)
    db.add(AuditLog(store_id=td.store_id, user_id=None, action="update", entity="product", entity_id=p.id, before=before, after=p.__dict__))
    db.commit(); db.refresh(p)
    return p