from __future__ import annotations
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.db import models

async def create_zone(db: AsyncSession, name: str, postal_code: str | None = None, geom: str | None = None):
    z = models.Zone(name=name, postal_code=postal_code, geom=geom)
    db.add(z)
    await db.commit()
    await db.refresh(z)
    return z

async def get_zone(db: AsyncSession, zone_id: int):
    q = await db.execute(select(models.Zone).where(models.Zone.id == zone_id))
    return q.scalars().first()

async def list_zones(db: AsyncSession, skip: int = 0, limit: int = 100):
    q = await db.execute(select(models.Zone).offset(skip).limit(limit))
    return q.scalars().all()

async def update_zone(db: AsyncSession, zone_id: int, name: str | None = None, postal_code: str | None = None,
                      geom: str | None = None):
    stmt = update(models.Zone).where(models.Zone.id == zone_id)
    values = {}
    if name is not None:
        values["name"] = name
    if postal_code is not None:
        values["postal_code"] = postal_code
    if geom is not None:
        values["geom"] = geom
    if values:
        stmt = stmt.values(**values)
        await db.execute(stmt)
        await db.commit()
    return await get_zone(db, zone_id)

async def delete_zone(db: AsyncSession, zone_id: int):
    await db.execute(delete(models.Zone).where(models.Zone.id == zone_id))
    await db.commit()
    return True
