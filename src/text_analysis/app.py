from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from src.text_analysis.models import AnalyzeRequest, TaskResponse, CreateTaskResponse
from src.text_analysis.storage import init_db, create_task, get_task, get_all_tasks
from src.text_analysis.worker import start_worker


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    start_worker()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/analyze", response_model=CreateTaskResponse)
def analyze(request: AnalyzeRequest):
    task_id = create_task(request.text)
    return CreateTaskResponse(task_id=task_id, status="pending")


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: str):
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return TaskResponse(**task)


@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    tasks = get_all_tasks()
    return [TaskResponse(**t) for t in tasks]