import asyncio
from db import SessionLocal
from models import User
from sqlalchemy import select

# INSERT USER
async def create_user():
    async with SessionLocal() as session:
        new_user = User(name="Dharshini", email="dharshini@gmail.com")

        session.add(new_user)     # stage data
        await session.commit()    # save to DB

        print("User added!")


# GET USERS
async def get_users():
    async with SessionLocal() as session:
        result = await session.execute(select(User))

        users = result.scalars().all()

        for user in users:
            print(user.id, user.name, user.email)


async def main():
    await create_user()
    await get_users()

asyncio.run(main())