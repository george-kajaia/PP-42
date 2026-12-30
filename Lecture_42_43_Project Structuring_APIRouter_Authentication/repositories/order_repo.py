from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Order

class OrderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_orders(self):
        select_all = select(Order)
        result = await self.db.scalars(select_all)

        return result.all()

    async def get_order_by_id(self, order_id: int):
        select_order = select(Order).where(Order.id == order_id)
        result = await self.db.scalars(select_order)

        order = result.first()

        return order

    async def create_order(self, user_id: int, product_id: int):
        order = Order(user_id = user_id, product_id = product_id)
        self.db.add(order)
        await self.db.commit()

        return order

    async def delete_order(self, order_id: int):
        order = await self.get_order_by_id(order_id)
        await self.db.delete(order)
        await self.db.commit()

        return order
        # return Nnone
