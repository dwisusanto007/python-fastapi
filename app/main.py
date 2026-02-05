from fastapi import FastAPI
from app.core.config import settings
from app.core.database import engine, Base
from app.api.v1 import products

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.include_router(products.router, prefix=f"{settings.API_V1_STR}/products", tags=["products"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Product API"}
