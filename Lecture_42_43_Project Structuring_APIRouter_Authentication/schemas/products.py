from pydantic import BaseModel, Field, ConfigDict

class ProductCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    name: str = Field(max_length=50)
    price: float