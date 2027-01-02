from sqlalchemy.ext.asyncio import AsyncSession
from repositories import UserRepository
from schemas import UserRegisterSchema
from fastapi import HTTPException, status
from core import hash_password as hash_password

class AuthService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def register(self, user: UserRegisterSchema):
        existing = await self.repository.get_user_by_email(user.email)
        if existing is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
        
        hashed_password = hash_password(user.password)
        
        new_user = await self.repository.create_user(name = user.name, email = user.email, hashed_password = hashed_password)

        return new_user
    