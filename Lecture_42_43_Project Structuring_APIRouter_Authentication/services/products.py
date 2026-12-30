from sqlalchemy.ext.asyncio import AsyncSession
from repositories import ProductRepository
from fastapi import HTTPException, status

class ProductService:
    def __init__(self, db: AsyncSession):
        self.repository = ProductRepository(db)


    async def get_product_by_id(self, product_id):
        product = await self.repository.get_product_by_id(product_id)

        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'Product not found')

        return product

    async def delete_product(self, product_id):
        product = await self.get_product_by_id(product_id)
        await self.repository.delete_product(product_id)
        
        return product    