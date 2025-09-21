from pydantic import BaseModel

class SaleItemIn(BaseModel):
    product_id: int
    qty: float
    unit_price: float

class SaleCreate(BaseModel):
    store_id: int
    cashier_id: int
    items: list[SaleItemIn]
    discount: float | None = None

class SaleOut(BaseModel):
    id: int
    store_id: int
    total: float
    discount: float
    tax: float
    profit: float
    class Config:
        from_attributes = True