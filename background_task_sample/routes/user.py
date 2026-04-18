from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from db import SessionLocal
from models import User
from dependencies import get_db
from utils.tasks import log_user_action

router = APIRouter()


# ---------------- CREATE ----------------
@router.post("/users")
async def create_user(
    name: str,
    email: str,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    user = User(name=name, email=email)

    db.add(user)
    await db.commit()
    await db.refresh(user)

    background_tasks.add_task(
        log_user_action,
        f"User created: {user.id}"
    )

    return user


# ---------------- READ ALL ----------------
@router.get("/users")
async def get_users(
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(User))
    users = result.scalars().all()

    background_tasks.add_task(
        log_user_action,
        "Fetched all users"
    )

    return users


# ---------------- READ ONE ----------------
@router.get("/users/{user_id}")
async def get_user(
    user_id: int,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()

    if not user:
        background_tasks.add_task(
            log_user_action,
            f"User not found: {user_id}"
        )
        raise HTTPException(status_code=404, detail="User not found")

    background_tasks.add_task(
        log_user_action,
        f"Fetched user: {user_id}"
    )

    return user


# ---------------- UPDATE ----------------
@router.put("/users/{user_id}")
async def update_user(
    user_id: int,
    name: str,
    email: str,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    old_name = user.name
    old_email = user.email

    user.name = name
    user.email = email

    await db.commit()
    await db.refresh(user)

    background_tasks.add_task(
        log_user_action,
        f"Updated user {user_id}: {old_name}->{name}, {old_email}->{email}"
    )

    return user


# ---------------- DELETE ----------------
@router.delete("/users/{user_id}")
async def delete_user(
    user_id: int,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    await db.delete(user)
    await db.commit()

    background_tasks.add_task(
        log_user_action,
        f"Deleted user: {user_id}"
    )

    return {"message": "User deleted"}