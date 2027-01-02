from pydantic import BaseModel, EmailStr


class UserRegisterSchema(BaseModel):
    name: str
    email: str
    password: str

class UserResponseSchema(BaseModel):
    name: str
    email: str
    is_active: bool    

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class TokenPairSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshTokenSchema(BaseModel):
    refresh_token: str