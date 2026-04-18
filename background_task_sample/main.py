from fastapi import FastAPI
from contextlib import asynccontextmanager

from db import engine, Base
from routes.user import router as user_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()


app = FastAPI(
    title="User CRUD API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(user_router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "API running"}