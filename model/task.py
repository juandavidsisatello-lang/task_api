from datetime import date
from typing import Optional
from .task_status import TaskStatus

class Task:
    def __init__(self, id: int, title: str, description: Optional[str] = None,
                 due_date: Optional[date] = None, status: TaskStatus = TaskStatus.PENDING):
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status
