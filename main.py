from fastapi import FastAPI
from controller.task_controller import router as task_router

app = FastAPI(title="Task API - Arquitectura Limpia")

app.include_router(task_router)

# Ejecutar con: uvicorn main:app --reload
