from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update, delete, func
from app.db import models
from typing import List

async def create_indicator(db: AsyncSession, payload: dict):
    ind = models.Indicator(**payload)
    db.add(ind)
    await db.commit()
    await db.refresh(ind)
    return ind

async def get_indicator(db: AsyncSession, indicator_id: int):
    q = await db.execute(select(models.Indicator).where(models.Indicator.id == indicator_id))
    return q.scalars().first()

async def list_indicators(db: AsyncSession, skip: int = 0, limit: int = 100):
    q = await db.execute(select(models.Indicator).offset(skip).limit(limit))
    return q.scalars().all()

async def filter_indicators(db: AsyncSession, from_dt=None, to_dt=None, zone_id=None, type_name=None, skip=0,
                            limit=100):
    q = select(models.Indicator)
    if from_dt is not None:
        q = q.where(models.Indicator.timestamp >= from_dt)
    if to_dt is not None:
        q = q.where(models.Indicator.timestamp <= to_dt)
    if zone_id is not None:
        q = q.where(models.Indicator.zone_id == zone_id)
    if type_name is not None:
        q = q.where(models.Indicator.type == type_name)
    q = q.offset(skip).limit(limit)
    r = await db.execute(q)
    return r.scalars().all()

async def aggregate_avg_by_period(db: AsyncSession, from_dt, to_dt, zone_id=None, type_name=None, period: str = "day"):
    if period == "day":
        label = func.strftime("%Y-%m-%d", models.Indicator.timestamp)
    else:
        label = func.strftime("%Y-%m", models.Indicator.timestamp)
    q = select(label.label("label"), func.avg(models.Indicator.value).label("avg")).where(
        models.Indicator.timestamp >= from_dt, models.Indicator.timestamp <= to_dt)
    if zone_id is not None:
        q = q.where(models.Indicator.zone_id == zone_id)
    if type_name is not None:
        q = q.where(models.Indicator.type == type_name)
    q = q.group_by("label").order_by("label")
    r = await db.execute(q)
    return [{"label": row.label, "avg": row.avg} for row in r]
