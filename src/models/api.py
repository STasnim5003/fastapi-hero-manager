from contextlib import asynccontextmanager
from fastapi import FastAPI
from .router import router
from .data import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router)  # ← Just 'router', not 'router.router'
