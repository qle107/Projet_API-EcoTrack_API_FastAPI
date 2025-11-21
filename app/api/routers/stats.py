from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from typing import List
from app.api.deps import get_db
from app.crud import crud_indicator

router = APIRouter()

@router.get("/air/averages")
async def air_averages(from_dt: datetime = Query(...), to_dt: datetime = Query(...), zone_id: int | None = None,
                       type: str | None = None, db: AsyncSession = Depends(get_db)):
    rows = await crud_indicator.aggregate_avg_by_period(db, from_dt, to_dt, zone_id, type, period="day")
    labels = [r["label"] for r in rows]
    series = [r["avg"] for r in rows]
    return {"labels": labels, "series": series}

@router.get("/co2/trend")
async def co2_trend(zone_id: int | None = None, from_dt: datetime = Query(...), to_dt: datetime = Query(...),
                    period: str = "monthly", db: AsyncSession = Depends(get_db)):
    rows = await crud_indicator.aggregate_avg_by_period(db, from_dt, to_dt, zone_id, "co2",
                                                        period="month" if period == "monthly" else "day")
    labels = [r["label"] for r in rows]
    series = [r["avg"] for r in rows]
    return {"labels": labels, "series": series}
