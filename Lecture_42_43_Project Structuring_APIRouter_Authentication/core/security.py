from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta, timezone
from core import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(plain_password: str) -> str:
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str, hash_password: str) -> bool:
    return pwd_context.verify(plain_password, hash_password)


def create_access_token(data: dict):
    to_encode = data.copy()
    current_time = datetime.utcnow()    
    expire_time = current_time + timedelta(minutes=settings.access_token_expire_minutes)

    to_encode.update({"exp": expire_time, "type": "access"})

    jwt_obj = jwt.encode(to_encode, settings.secret, algorithm=settings.algorithm)
    
    return  jwt_obj


def create_refresh_token(data: dict):
    to_encode = data.copy()
    current_time = datetime.utcnow()
    expire_time = current_time + timedelta(days=settings.refresh_token_expire_days)

    to_encode.update({"exp": expire_time, "type": "refresh"})

    return jwt.encode(to_encode, settings.secret, algorithm=settings.algorithm)


def decode_token(token: str):
    try:
        payload = jwt.decode(token, settings.secret, algorithms=[settings.algorithm])

        return payload
    except Exception as e:
        print(e)
        return None
