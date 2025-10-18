from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import date
from model.task import Task
from model.task_status import TaskStatus

class ITaskRepository(ABC):

    @abstractmethod
    def save(self, task: Task) -> Task:
        pass

    @abstractmethod
    def find_all(self, status: Optional[TaskStatus]) -> List[Task]:
        pass

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[Task]:
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        pass

    @abstractmethod
    def find_overdue(self, today: date) -> List[Task]:
        pass
