from fastapi import APIRouter, HTTPException
from typing import List
from ..schemas import ProductCreate, OrderCreate
from ..models import Product, Order
from .. import crud

router = APIRouter(
    prefix="/shopkeeper",
    tags=["Shopkeeper"]
)

@router.get("/test")
async def test_shopkeeper():
    return {"message": "Shopkeeper API working"}

@router.post("/products", response_model=dict)
async def create_product(product: ProductCreate):
    try:
        db_product = await crud.create_product(product)
        return {
            "message": "Product created successfully", 
            "product": {
                "id": str(db_product.id), 
                "name": db_product.name, 
                "price": db_product.price,
                "quantity": db_product.quantity
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/products")
async def get_products():
    try:
        products = await crud.get_products()
        return {
            "products": [
                {
                    "id": str(product.id), 
                    "name": product.name, 
                    "price": product.price,
                    "quantity": product.quantity
                } 
                for product in products
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/products/{product_id}")
async def get_product(product_id: str):
    try:
        product = await crud.get_product(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return {
            "product": {
                "id": str(product.id), 
                "name": product.name, 
                "price": product.price,
                "quantity": product.quantity
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/products/{product_id}")
async def delete_product(product_id: str):
    try:
        deleted = await crud.delete_product(product_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Product not found")
        return {"message": "Product deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/orders", response_model=dict)
async def create_order(order: OrderCreate):
    try:
        db_order = await crud.create_order(order)
        return {
            "message": "Order created successfully",
            "order": {
                "id": str(db_order.id),
                "product_id": db_order.product_id,
                "quantity": db_order.quantity,
                "customer_name": db_order.customer_name,
                "total_price": db_order.total_price
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/orders")
async def get_orders():
    try:
        orders = await crud.get_orders()
        return {
            "orders": [
                {
                    "id": str(order.id),
                    "product_id": order.product_id,
                    "quantity": order.quantity,
                    "customer_name": order.customer_name,
                    "total_price": order.total_price
                }
                for order in orders
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))