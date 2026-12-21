from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, List
from enum import Enum
from datetime import date

class UserRole(str, Enum):
    STUDENT = "student"
    TEACHER = "teacher"
    ADMIN = "admin"

class UserPermissionRequest(BaseModel):
    name: str

# class UserCreateRequest(BaseModel):
#     id: int
#     name: str
#     age: int | None= None
#     email: Optional[str] = None
#     password: str
#     course: List[str] = []
#     role: UserRole = UserRole.STUDENT

class UserCreateRequest(BaseModel):
    user_id: int = Field(alias="UserId", gt=0, description="The unique identifier for the user")
    name: str = Field(min_length=2, max_length=30)
    age: int | None = Field(default=None, gt=1, le=120)    
    email: str = Field(pattern=r"^[^@]+@[^@]+\.[^@]+$", examples=["user@example.com"])
    password: str
    course: List[str] = []
    role: UserRole = UserRole.STUDENT
    start_date: date = Field(default=date.today())
    end_date: date = Field(default=date.today())
    permissions: List[UserPermissionRequest]

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):        
        return value.lower()


    @model_validator(mode="after")    
    def check_dates(self):
        if self.start_date > self.end_date:
            raise  ValueError("Start date must be before end date")
        return self


class UserCreateResponse(BaseModel):
    name: str
    age: Optional[int] = None
