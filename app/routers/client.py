from fastapi import APIRouter, HTTPException
from typing import List
from ..schemas import ItemCreate
from ..models import Product
from .. import crud

router = APIRouter(
    prefix="/client",
    tags=["Client"]
)

@router.get("/test")
async def test_client():
    return {"message": "Client API working"}

@router.post("/create-item", response_model=dict)
async def create_item(item: ItemCreate):
    try:
        db_item = await crud.create_item(item)
        return {
            "message": "Item created successfully", 
            "item": {
                "id": str(db_item.id), 
                "name": db_item.name, 
                "price": db_item.price
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/items")
async def get_items():
    try:
        items = await crud.get_products()
        return {
            "items": [
                {
                    "id": str(item.id), 
                    "name": item.name, 
                    "price": item.price,
                    "quantity": item.quantity
                } 
                for item in items
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))