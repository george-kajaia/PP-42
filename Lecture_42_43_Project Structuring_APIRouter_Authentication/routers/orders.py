from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from sqlalchemy import select
from models import Order
from schemas import OrderCreateSchema
from repositories import OrderRepository
from services import OrderService

router = APIRouter(prefix='/orders', tags = ['orders'])

@router.get("/")
async def get_orders(db: AsyncSession = Depends(get_db)):
    order_repo = OrderRepository(db)
    orders = await order_repo.get_all_orders()
    
    #return {"message": "get orders"}   
    return orders


@router.get("/{order_id}")
async def get_order(order_id: int, db: AsyncSession = Depends(get_db)):
    order_serv = OrderService(db)
    order = await order_serv.get_order_by_id(order_id)
    
    #return {"message": "get order"}
    return order


@router.post("/")
async def create_order(order: OrderCreateSchema, db: AsyncSession = Depends(get_db)):
    order_repo = OrderRepository(db)
    new_order = await order_repo.create_order(order.user_id, order.product_id)

    #return {"message": "order created"}
    return new_order


@router.delete("/{order_id}")
async def delete_order(order_id: int, db: AsyncSession = Depends(get_db)):
    order_serv = OrderService(db)
    order = await order_serv.delete_order(order_id)

    #return {"message": "order deleted"}
    return order
