from sqlalchemy import select

from src.database import TaskTable, new_session
from src.schemas.task import TaskAddSchema, TaskSchema


class TaskRepository:

    @classmethod
    async def add_task(cls, data: TaskAddSchema) -> int:
        async with new_session() as session:
            task_dict = data.model_dump()

            task = TaskTable(**task_dict)
            session.add(task)
            await session.flush()
            await session.commit()
            return task.id

    @classmethod
    async def get_tasks(cls):
        async with new_session() as session:
            query = select(TaskTable)
            result = await session.execute(query)
            tasks = result.scalars().all()
            # task_model = [TaskSchema.model_validate(task) for task in tasks]
            return tasks