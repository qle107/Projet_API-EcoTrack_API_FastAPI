from __future__ import annotations
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.db import models
from app.core.security import get_password_hash
from app.models.enums import UserRole

async def get_user_by_email(db: AsyncSession, email: str):
    q = await db.execute(select(models.User).where(models.User.email == email))
    return q.scalars().first()

async def get_user(db: AsyncSession, user_id: int):
    q = await db.execute(select(models.User).where(models.User.id == user_id))
    return q.scalars().first()

async def create_user(db, email: str, password: str, role: UserRole = UserRole.user):
    user = models.User(
        email=email,
        hashed_password=get_password_hash(password),
        role=role,
        is_active=True,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def list_users(db: AsyncSession, skip: int = 0, limit: int = 100):
    q = await db.execute(select(models.User).offset(skip).limit(limit))
    return q.scalars().all()

async def update_user(db: AsyncSession, user_id: int, is_active: bool | None = None, role: str | None = None):
    stmt = update(models.User).where(models.User.id == user_id)
    values = {}
    if is_active is not None:
        values["is_active"] = is_active
    if role is not None:
        values["role"] = role
    if values:
        stmt = stmt.values(**values)
        await db.execute(stmt)
        await db.commit()
    return await get_user(db, user_id)

async def delete_user(db: AsyncSession, user_id: int):
    await db.execute(delete(models.User).where(models.User.id == user_id))
    await db.commit()
    return True



