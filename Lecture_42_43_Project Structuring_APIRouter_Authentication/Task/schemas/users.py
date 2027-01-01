from pydantic import BaseModel, Field, ConfigDict, EmailStr, field_validator

class UserCreateSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length = 8, max_length = 72, description = "Password must be between 8 and 72 characters long.")    
    is_active: bool = Field(default = True)

    @field_validator("email", mode="before")
    @classmethod
    def check_email_length(cls, value):
        if isinstance(value, str) and len(value) > 100:
            raise ValueError("Email must be at most 100 characters long")
        return value

class UserResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    is_active: bool