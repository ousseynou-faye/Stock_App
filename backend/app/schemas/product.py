from pydantic import BaseModel, Field

class ProductBase(BaseModel):
    sku: str
    name: str
    category_id: int
    store_id: int
    unit_price: float = Field(ge=0)
    cost_price: float = Field(ge=0)
    stock_qty: float = 0

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: str | None = None
    category_id: int | None = None
    unit_price: float | None = None
    cost_price: float | None = None

class ProductOut(ProductBase):
    id: int
    class Config:
        from_attributes = True