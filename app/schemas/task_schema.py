from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.task_model import StatusEnum, PriorityEnum


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.todo
    priority: PriorityEnum = PriorityEnum.medium


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    priority: Optional[PriorityEnum] = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: StatusEnum
    priority: PriorityEnum
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
