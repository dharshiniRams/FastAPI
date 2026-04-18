from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from dependencies.db import get_db
from schemas.auth import RegisterSchema, LoginSchema
from services.auth_service import register_user, login_user
from dependencies.auth import get_current_user

router = APIRouter()


@router.post("/register")
async def register(data: RegisterSchema, db: AsyncSession = Depends(get_db)):
    return await register_user(db, data)


@router.post("/login")
async def login(data: LoginSchema, db: AsyncSession = Depends(get_db)):
    return await login_user(db, data)


@router.get("/me")
async def get_me(user_id: int = Depends(get_current_user)):
    return {"user_id": user_id}