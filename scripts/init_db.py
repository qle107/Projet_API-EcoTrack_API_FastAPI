import asyncio
from sqlalchemy import select
from app.db.session import engine, AsyncSessionLocal
from app.db.base import Base
from app.db.models import User
from app.core.security import get_password_hash

async def init():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.email == "admin@admin.com"))
        user = result.scalars().first()

        if not user:
            admin = User(
                email="admin@admin.com",
                hashed_password=get_password_hash("admin"),
                role="admin"
            )
            db.add(admin)
            await db.commit()

asyncio.run(init())
