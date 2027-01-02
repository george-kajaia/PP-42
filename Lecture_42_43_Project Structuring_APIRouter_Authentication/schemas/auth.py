from pydantic import BaseModel

class UserRegisterSchema(BaseModel):
    name: str
    email: str
    password: str

class UserResponseSchema(BaseModel):
    name: str
    email: str
    is_active: bool    