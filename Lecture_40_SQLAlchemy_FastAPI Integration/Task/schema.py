from pydantic import BaseModel, ConfigDict

class BookSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    pages: int
    is_available: bool


class BookResponseSchema(BaseModel):
    Books: list[BookSchema]