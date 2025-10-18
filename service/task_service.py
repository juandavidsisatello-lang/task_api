from datetime import date
from typing import List, Optional
from dto.task_dto import TaskDTO
from model.task import Task
from model.task_status import TaskStatus
from repository.i_task_repository import ITaskRepository

class TaskService:
    def __init__(self, repository: ITaskRepository):
        self.repository = repository

    def create(self, title: str, description: Optional[str], due_date: Optional[date]) -> TaskDTO:
        task = Task(None, title, description, due_date)
        saved = self.repository.save(task)
        return TaskDTO(**vars(saved))

    def list(self, status: Optional[TaskStatus]) -> List[TaskDTO]:
        tasks = self.repository.find_all(status)
        return [TaskDTO(**vars(t)) for t in tasks]

    def update_status(self, id: int, status: TaskStatus) -> TaskDTO:
        task = self.repository.find_by_id(id)
        if not task:
            raise ValueError("Task not found")
        task.status = status
        updated = self.repository.save(task)
        return TaskDTO(**vars(updated))

    def delete(self, id: int) -> None:
        self.repository.delete(id)

    def list_overdue(self, today: date) -> List[TaskDTO]:
        tasks = self.repository.find_overdue(today)
        return [TaskDTO(**vars(t)) for t in tasks]
