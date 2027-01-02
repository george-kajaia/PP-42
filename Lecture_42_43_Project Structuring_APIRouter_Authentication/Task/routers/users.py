from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from schemas import UserCreateSchema, UserResponseSchema
from services import UserService

router = APIRouter(prefix='/users', tags = ['users'])

@router.get("/", response_model=list[UserResponseSchema])
async def get_users(db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    users = await user_serv.get_all_users()
    
    return users


@router.get("/{user_id}", response_model=UserResponseSchema)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    user = await user_serv.get_user_by_id(user_id)
    
    return user


@router.post("/", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreateSchema, db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    new_user = await user_serv.create_user(user)

    return new_user


# @router.delete("/{user_id}", response_model=UserResponseSchema)
# async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
#     user_serv = UserService(db)
#     user = await user_serv.delete_user(user_id)

#     return user
