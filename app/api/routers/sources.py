from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.api.deps import get_db, require_admin
from app.crud import crud_source
from app.schemas.source import SourceCreate, SourceRead

router = APIRouter()

@router.post("/", response_model=SourceRead)
async def create_source(payload: SourceCreate, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    return await crud_source.create_source(db, payload.name, payload.url, payload.metadata)

@router.get("/", response_model=List[SourceRead])
async def list_sources(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_source.list_sources(db, skip, limit)

@router.get("/{source_id}", response_model=SourceRead)
async def read_source(source_id: int, db: AsyncSession = Depends(get_db)):
    s = await crud_source.get_source(db, source_id)
    if not s:
        raise HTTPException(status_code=404, detail="Source not found")
    return s

@router.patch("/{source_id}", response_model=SourceRead)
async def patch_source(source_id: int, payload: SourceCreate, db: AsyncSession = Depends(get_db),
                       admin=Depends(require_admin)):
    return await crud_source.update_source(db, source_id, name=payload.name, url=payload.url, extra=payload.extra)

@router.delete("/{source_id}")
async def delete_source(source_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    await crud_source.delete_source(db, source_id)
    return {"ok": True}
