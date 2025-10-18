from fastapi import APIRouter, HTTPException
from datetime import date
from typing import Optional
from dto.task_dto import TaskDTO
from service.task_service import TaskService
from repository.in_memory_task_repository import InMemoryTaskRepository
from model.task_status import TaskStatus

router = APIRouter()

repository = InMemoryTaskRepository()
service = TaskService(repository)

@router.post("/tasks", response_model=TaskDTO)
def create_task(title: str, description: Optional[str] = None, due_date: Optional[date] = None):
    return service.create(title, description, due_date)

@router.get("/tasks", response_model=list[TaskDTO])
def list_tasks(status: Optional[TaskStatus] = None):
    return service.list(status)

@router.patch("/tasks/{id}/status", response_model=TaskDTO)
def update_status(id: int, status: TaskStatus):
    try:
        return service.update_status(id, status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/tasks/{id}")
def delete_task(id: int):
    service.delete(id)
    return {"message": "Task deleted"}

@router.get("/tasks/overdue", response_model=list[TaskDTO])
def list_overdue():
    today = date.today()
    return service.list_overdue(today)
