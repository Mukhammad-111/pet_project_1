from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import Mapped, mapped_column

from src.models.task import TaskModel

engine = create_async_engine(
    "sqlite+aiosqlite:///tasks.db"
)

new_session = async_sessionmaker(engine, expire_on_commit=False)


class TaskTable(TaskModel):
    __tablename__ = 'tasks'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    descriptions: Mapped[str | None]


async def create_table():
    async with engine.begin() as conn:
        await conn.run_sync(TaskModel.metadata.create_all)


async def drop_table():
    async with engine.begin() as conn:
        await conn.run_sync(TaskModel.metadata.drop_all)