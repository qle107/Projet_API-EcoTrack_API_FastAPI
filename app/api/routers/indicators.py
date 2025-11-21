from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from datetime import datetime
from app.api.deps import get_db, get_current_user, require_admin
from app.crud import crud_indicator
from app.schemas.indicators import IndicatorCreate, IndicatorRead

router = APIRouter()

@router.post("/", response_model=IndicatorRead)
async def create_indicator(payload: IndicatorCreate, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    return await crud_indicator.create_indicator(db, payload.dict())

@router.get("/", response_model=List[IndicatorRead])
async def list_indicators(from_dt: datetime | None = Query(None), to_dt: datetime | None = Query(None),
                          zone_id: int | None = None, type: str | None = None, skip: int = 0, limit: int = 100,
                          db: AsyncSession = Depends(get_db)):
    return await crud_indicator.filter_indicators(db, from_dt, to_dt, zone_id, type, skip, limit)

@router.get("/{indicator_id}", response_model=IndicatorRead)
async def read_indicator(indicator_id: int, db: AsyncSession = Depends(get_db)):
    i = await crud_indicator.get_indicator(db, indicator_id)
    if not i:
        raise HTTPException(status_code=404, detail="Indicator not found")
    return i

@router.delete("/{indicator_id}")
async def delete_indicator(indicator_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    await crud_indicator.delete_indicator(db, indicator_id)
    return {"ok": True}
