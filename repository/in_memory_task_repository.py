from typing import List, Optional
from datetime import date
from model.task import Task
from model.task_status import TaskStatus
from .i_task_repository import ITaskRepository

class InMemoryTaskRepository(ITaskRepository):
    def __init__(self):
        self.store: List[Task] = []
        self.next_id = 1

    def save(self, task: Task) -> Task:
        if task.id is None:
            task.id = self.next_id
            self.next_id += 1
            self.store.append(task)
        else:
            for i, t in enumerate(self.store):
                if t.id == task.id:
                    self.store[i] = task
        return task

    def find_all(self, status: Optional[TaskStatus]) -> List[Task]:
        if status:
            return [t for t in self.store if t.status == status]
        return self.store

    def find_by_id(self, id: int) -> Optional[Task]:
        for t in self.store:
            if t.id == id:
                return t
        return None

    def delete(self, id: int) -> None:
        self.store = [t for t in self.store if t.id != id]

    def find_overdue(self, today: date) -> List[Task]:
        return [t for t in self.store if t.due_date and t.due_date < today and t.status != TaskStatus.DONE]
