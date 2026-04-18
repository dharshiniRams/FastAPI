from fastapi import FastAPI
from db import engine, Base
import models

from routes.auth import router as auth_router

app = FastAPI(title="Auth Service")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(auth_router, prefix="/auth", tags=["Auth"])


@app.get("/")
async def root():
    return {"message": "Auth service running"}