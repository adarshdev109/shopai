from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import shopkeeper_router, client_router

app = FastAPI(title="Shop Management API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(shopkeeper_router)
app.include_router(client_router)

@app.get("/")
async def root():
    return {"status": "API running", "database": "MongoDB"}