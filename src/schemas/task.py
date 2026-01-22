from typing import Optional

from pydantic import BaseModel


class TaskAddSchema(BaseModel):
    name: str
    descriptions: Optional[str] = None


class TaskSchema(TaskAddSchema):
    id: int


class TaskIdSchema(BaseModel):
    task_id: int