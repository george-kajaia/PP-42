from fastapi import APIRouter, Depends, status
from schemas import UserRegisterSchema, UserResponseSchema, LoginSchema, RefreshTokenSchema
from sqlalchemy.ext.asyncio import AsyncSession
from core import get_db
from schemas.auth import TokenPairSchema
from services import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def register_user(data: UserRegisterSchema, db: AsyncSession = Depends(get_db)):  
    auth_service = AuthService(db)

    user = await auth_service.register(data)

    return user

@router.post("/login", response_model=TokenPairSchema, status_code=status.HTTP_200_OK)
async def login(data: LoginSchema, db: AsyncSession = Depends(get_db)):
    auth_service = AuthService(db)

    token = await auth_service.login(data)

    return token


@router.post("/refresh", response_model=TokenPairSchema, status_code=status.HTTP_200_OK)
async def refresh_token(data: RefreshTokenSchema, db: AsyncSession = Depends(get_db)):
    auth_service = AuthService(db)

    token = await auth_service.refresh_token(data.refresh_token)

    return token    