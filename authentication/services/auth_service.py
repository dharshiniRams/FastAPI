from sqlalchemy import select
from fastapi import HTTPException
import models

from utils.auth import hash_password, verify_password, create_access_token


async def register_user(db, data):
    result = await db.execute(
        select(models.User).where(models.User.email == data.email)
    )

    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already exists")

    user = models.User(
        name=data.name,
        email=data.email,
        password=hash_password(data.password)
    )

    db.add(user)
    await db.commit()

    return {"message": "User registered"}


async def login_user(db, data):
    result = await db.execute(
        select(models.User).where(models.User.email == data.email)
    )

    user = result.scalar_one_or_none()

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token({"user_id": user.id})

    return {"access_token": token}