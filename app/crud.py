from typing import List, Optional
from bson import ObjectId
from .database import products_collection, orders_collection
from .models import Product, Order
from .schemas import ProductCreate, OrderCreate, ItemCreate

async def create_product(product: ProductCreate) -> Product:
    product_dict = product.model_dump()
    result = await products_collection.insert_one(product_dict)
    product_dict["_id"] = result.inserted_id
    return Product(**product_dict)

async def create_item(item: ItemCreate) -> Product:
    item_dict = {"name": item.name, "price": item.price, "quantity": 0}
    result = await products_collection.insert_one(item_dict)
    item_dict["_id"] = result.inserted_id
    return Product(**item_dict)

async def get_products() -> List[Product]:
    products = []
    async for product in products_collection.find():
        products.append(Product(**product))
    return products

async def get_product(product_id: str) -> Optional[Product]:
    if not ObjectId.is_valid(product_id):
        return None
    product = await products_collection.find_one({"_id": ObjectId(product_id)})
    if product:
        return Product(**product)
    return None

async def delete_product(product_id: str) -> bool:
    if not ObjectId.is_valid(product_id):
        return False
    result = await products_collection.delete_one({"_id": ObjectId(product_id)})
    return result.deleted_count > 0

async def create_order(order: OrderCreate) -> Order:
    # Get product to calculate total price
    product = await get_product(order.product_id)
    if not product:
        raise ValueError("Product not found")
    
    total_price = product.price * order.quantity
    order_dict = {
        "product_id": order.product_id,
        "quantity": order.quantity,
        "customer_name": order.customer_name,
        "total_price": total_price
    }
    
    result = await orders_collection.insert_one(order_dict)
    order_dict["_id"] = result.inserted_id
    return Order(**order_dict)

async def get_orders() -> List[Order]:
    orders = []
    async for order in orders_collection.find():
        orders.append(Order(**order))
    return orders