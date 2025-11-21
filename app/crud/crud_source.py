from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.db import models

async def create_source(db: AsyncSession, name: str, url: str | None = None, extra: dict | None = None):
    s = models.Source(name=name, url=url, extra=extra)
    db.add(s)
    await db.commit()
    await db.refresh(s)
    return s

async def get_source(db: AsyncSession, source_id: int):
    q = await db.execute(select(models.Source).where(models.Source.id == source_id))
    return q.scalars().first()

async def list_sources(db: AsyncSession, skip: int = 0, limit: int = 100):
    q = await db.execute(select(models.Source).offset(skip).limit(limit))
    return q.scalars().all()

async def update_source(db: AsyncSession, source_id: int, **kwargs):
    stmt = update(models.Source).where(models.Source.id == source_id).values(**kwargs)
    await db.execute(stmt)
    await db.commit()
    return await get_source(db, source_id)

async def delete_source(db: AsyncSession, source_id: int):
    await db.execute(delete(models.Source).where(models.Source.id == source_id))
    await db.commit()
    return True
