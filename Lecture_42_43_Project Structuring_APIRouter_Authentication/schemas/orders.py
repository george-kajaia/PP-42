from pydantic import BaseModel, Field, ConfigDict

class OrderCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    user_id: int
    product_id: int