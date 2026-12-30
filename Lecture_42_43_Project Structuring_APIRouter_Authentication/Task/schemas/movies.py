from pydantic import BaseModel, Field, ConfigDict

class MovieCreateSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)   
   
    title: str = Field(max_length=50)
    director: str = Field(max_length=50)
    release_year: int = Field(gt=1900)
    duration_minutes: int = Field(gt=0)
    is_deleted: bool


class MovieUpdateSchema(BaseModel):
    title: str | None = Field(default=None, max_length=50)
    director: str | None = Field(default=None, max_length=50)
    release_year: int | None = Field(default=None, gt=1900)
    duration_minutes: int | None = Field(default=None, gt=0)
    is_deleted: bool | None = None