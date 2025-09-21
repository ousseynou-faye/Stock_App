from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.api.deps import get_db, get_current_token
from app.models.sale import Sale, SaleItem

router = APIRouter(prefix="/reports", tags=["reports"])  

@router.get("/kpi")
def kpi(db: Session = Depends(get_db), td=Depends(get_current_token)):
    q = db.query(func.coalesce(func.sum(Sale.total), 0), func.coalesce(func.sum(Sale.profit), 0)).filter(Sale.store_id==td.store_id)
    sales, profit = q.first()
    top = (
        db.query(SaleItem.product_id, func.sum(SaleItem.qty).label("q"))
        .join(Sale, SaleItem.sale_id==Sale.id)
        .filter(Sale.store_id==td.store_id)
        .group_by(SaleItem.product_id)
        .order_by(desc("q")).limit(5).all()
    )
    return {"total_sales": float(sales), "total_profit": float(profit), "top_products": [dict(pid=p, qty=float(q)) for p,q in top]}