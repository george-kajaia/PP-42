from pydantic import BaseModel, EmailStr, Field

class UserRegisterSchema(BaseModel):
    name: str    
    email: EmailStr
    password: str
