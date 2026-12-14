from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from enums import Priority, TaskStatus
from datetime import date

class TaskCreateRequest(BaseModel):
    title: str = Field(min_length=2, max_length=30)
    description: Optional[str] = Field(default=None, max_length=5000)
    estimated_hours: float = Field(ge=0, le=100)
    task_code: str = Field(pattern=r"^TSK-\d{3}$", examples=["TSK-001", "TSK-123"])
    priority: Priority
    status: TaskStatus
    start_date: date = Field(default=date.today())
    due_date: date = Field(default=date.today())

    @model_validator(mode="after")    
    def check_dates(self):
        if self.start_date > self.due_date:
            raise  ValueError("Start date must be before due date")
        return self