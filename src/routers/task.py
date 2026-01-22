from typing import Annotated

from fastapi import APIRouter, Depends

from src.repositorys.task import TaskRepository
from src.schemas.task import TaskAddSchema, TaskSchema, TaskIdSchema

router = APIRouter(
    prefix="/task"
)


@router.post("")
async def add_task(
        task: Annotated[TaskAddSchema, Depends()],
) -> TaskIdSchema:
    task_id = await TaskRepository.add_task(task)
    return {"task_id": task_id}


@router.get("")
async def get_tasks() -> list[TaskSchema]:
    tasks = await TaskRepository.get_tasks()
    return tasks
