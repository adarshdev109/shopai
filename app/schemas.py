from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    quantity: int = 0

class OrderCreate(BaseModel):
    product_id: str  # Changed from int to str for MongoDB ObjectId
    quantity: int
    customer_name: str

class ItemCreate(BaseModel):
    name: str
    price: float