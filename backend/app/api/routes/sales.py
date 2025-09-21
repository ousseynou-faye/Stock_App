from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_token, require_role
from app.models.user import UserRole
from app.models.product import Product
from app.models.sale import Sale, SaleItem
from app.models.stock_move import StockMove
from app.schemas.sale import SaleCreate, SaleOut

router = APIRouter(prefix="/sales", tags=["sales"])

@router.post("/", response_model=SaleOut, dependencies=[Depends(require_role(UserRole.admin, UserRole.manager, UserRole.cashier))])
def create_sale(payload: SaleCreate, db: Session = Depends(get_db), td=Depends(get_current_token)):
    if payload.store_id != td.store_id and td.role != UserRole.admin:
        raise HTTPException(403, "Cross-store write forbidden")

    sale = Sale(store_id=payload.store_id, cashier_id=payload.cashier_id, total=0, tax=0, discount=payload.discount or 0, profit=0)
    db.add(sale); db.flush()

    total = 0; profit = 0
    for it in payload.items:
        p = db.get(Product, it.product_id)
        if not p or p.store_id != payload.store_id:
            raise HTTPException(400, "Invalid product")
        if p.stock_qty < it.qty:
            raise HTTPException(400, f"Insufficient stock for {p.name}")

        subtotal = float(it.qty) * float(it.unit_price)
        line_profit = subtotal - float(it.qty) * float(p.cost_price)
        total += subtotal; profit += line_profit

        p.stock_qty = float(p.stock_qty) - float(it.qty)
        db.add(SaleItem(sale_id=sale.id, product_id=p.id, qty=it.qty, unit_price=it.unit_price, cost=p.cost_price, subtotal=subtotal, profit=line_profit))
        db.add(StockMove(product_id=p.id, store_id=payload.store_id, qty_change=-it.qty, reason="sale", ref_type="sale", ref_id=sale.id))

    sale.total = total - (payload.discount or 0)
    sale.profit = profit

    db.commit(); db.refresh(sale)
    return sale