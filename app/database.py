from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
import os

# MongoDB connection settings
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = "shopai_db"

# Async MongoDB client for FastAPI
client = AsyncIOMotorClient(MONGODB_URL)
database = client[DATABASE_NAME]

# Sync MongoDB client for non-async operations
sync_client = MongoClient(MONGODB_URL)
sync_database = sync_client[DATABASE_NAME]

# Collections
products_collection = database.products
orders_collection = database.orders

# Sync collections
sync_products_collection = sync_database.products
sync_orders_collection = sync_database.orders