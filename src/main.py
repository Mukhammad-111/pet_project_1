import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.database import create_table, drop_table
from src.routers.task import router as task_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await drop_table()
    print("База очишено")
    await create_table()
    print("База готова к работе")
    yield
    print('Выключение')


app = FastAPI(lifespan=lifespan)

app.include_router(task_router)
#
# if __name__ == "__main__":
#     uvicorn.run("main.app", host="0.0.0.0", port=8000)
