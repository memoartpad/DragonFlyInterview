from __future__ import annotations

from typing import Optional
from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""
    complete: bool = False

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    complete: Optional[bool] = None

class TaskRead(TaskBase):
    id: int

    model_config = {"from_attributes": True}