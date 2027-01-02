from sqlalchemy.ext.asyncio import AsyncSession
from repositories import UserRepository
from fastapi import HTTPException, status
from schemas import UserCreateSchema
from core import hash_password


class UserService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)


    async def get_all_users(self):
        users = await self.repository.get_all_users()

        return users


    async def get_user_by_id(self, user_id):
        user = await self.repository.get_user_by_id(user_id)

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = 'User not found')

        return user


    async def create_user(self, user: UserCreateSchema):
        existing = await self.repository.get_user_by_email(user.email)
        if existing is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
        
        hashed_password = hash_password(user.password)
        
        new_user = await self.repository.create_user(email = user.email, hash_password = hashed_password, is_active = user.is_active)

        return new_user


    # async def delete_user(self, user_id):
        user = await self.get_user_by_id(user_id)
        await self.repository.delete_user(user_id)
        
        return user    