from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.api.deps import get_db, require_admin
from app.crud import crud_zone
from app.schemas.zones import ZoneCreate, ZoneRead

router = APIRouter()

@router.post("/", response_model=ZoneRead)
async def create_zone(payload: ZoneCreate, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    return await crud_zone.create_zone(db, payload.name, payload.postal_code, payload.geom)

@router.get("/", response_model=List[ZoneRead])
async def list_zones(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_zone.list_zones(db, skip, limit)

@router.get("/{zone_id}", response_model=ZoneRead)
async def read_zone(zone_id: int, db: AsyncSession = Depends(get_db)):
    z = await crud_zone.get_zone(db, zone_id)
    if not z:
        raise HTTPException(status_code=404, detail="Zone not found")
    return z

@router.patch("/{zone_id}", response_model=ZoneRead)
async def patch_zone(zone_id: int, payload: ZoneCreate, db: AsyncSession = Depends(get_db),
                     admin=Depends(require_admin)):
    return await crud_zone.update_zone(db, zone_id, payload.name, payload.postal_code, payload.geom)

@router.delete("/{zone_id}")
async def delete_zone(zone_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    await crud_zone.delete_zone(db, zone_id)
    return {"ok": True}
