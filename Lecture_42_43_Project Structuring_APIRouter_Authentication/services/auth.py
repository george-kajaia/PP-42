from sqlalchemy.ext.asyncio import AsyncSession
from Task.core.security import verify_password
from repositories import UserRepository
from schemas import UserRegisterSchema, LoginSchema, TokenPairSchema
from fastapi import HTTPException, status
from core import hash_password, verify_password, create_access_token, decode_token, create_refresh_token
from jose import JWTError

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

    async def login(self, data: LoginSchema):
        user = await self.repository.get_user_by_email(data.email)

        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        elif user.is_active is False:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        
        password_ok = verify_password(data.password, user.hash_password)
        
        if not password_ok:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

        return await self._issue_token(user)

    async def refresh_token(self, refresh_token: str):
        try:
            payload = decode_token(refresh_token)
        except JWTError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

        if payload is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token is invalid or expired")

        if payload is None or payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong token type")

        user = await self.repository.get_user_by_id(int(payload.get("sub")))
        if user is None or not user.is_active:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found or inactive")

        return await self._issue_token(user)

    async def _issue_token(self, user):
        toke_data = {"sub": str(user.id), "name": user.name, "email": user.email, "is_active": user.is_active}
        access_token = create_access_token(data = toke_data)

        refresh_data = {"sub": str(user.id)}       
        refresh_token = create_refresh_token(data = refresh_data)

        return TokenPairSchema(access_token=access_token, refresh_token=refresh_token)
        