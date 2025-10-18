from datetime import date
from typing import Optional
from pydantic import BaseModel
from model.task_status import TaskStatus

class TaskDTO(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    due_date: Optional[date] = None
    status: TaskStatus
