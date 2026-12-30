from sqlalchemy.ext.asyncio import AsyncSession
from repositories import OrderRepository
from fastapi import HTTPException, status

class OrderService:
    def __init__(self, db: AsyncSession):
        self.repository = OrderRepository(db)


    async def get_order_by_id(self, order_id):
        order = await self.repository.get_order_by_id(order_id)

        if not order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'Order not found')

        return order

    async def delete_order(self, order_id):
        order = await self.get_order_by_id(order_id)
        await self.repository.delete_order(order_id)
        
        return order