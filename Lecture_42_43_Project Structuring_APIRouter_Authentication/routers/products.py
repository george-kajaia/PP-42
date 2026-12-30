from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from sqlalchemy import select
from models import Product
from schemas import ProductCreateSchema
from repositories import ProductRepository
from services import ProductService

router = APIRouter(prefix='/products', tags = ['products'])

@router.get("/")
async def get_products(db: AsyncSession = Depends(get_db)):
    product_repo = ProductRepository(db)
    products = await product_repo.get_all_products()
    return {"message": "get products"}     


@router.get("/{product_id}")
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    product_serv = ProductService(db)
    product = await product_serv.get_product_by_id(product_id)
    
    return {"message": "get product"}


@router.post("/")
async def create_product(product: ProductCreateSchema, db: AsyncSession = Depends(get_db)):
    product_repo = ProductRepository(db)
    new_product = await product_repo.create_product(name = product.name, price = product.price)

    return {"message": "product created"}


@router.delete("/{product_id}")
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    product_serv = ProductService(db)
    product = await product_serv.delete_product(product_id)

    return {"message": "product deleted"}
