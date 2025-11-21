from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio
import csv
from io import StringIO
from datetime import datetime
from app.api.deps import get_db, require_admin
from app.crud import crud_source, crud_zone, crud_indicator

router = APIRouter()

@router.post("/csv")
async def upload_csv(file: UploadFile = File(...), db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    content = await file.read()
    s = content.decode("utf-8")
    reader = csv.DictReader(StringIO(s))
    created = []
    for row in reader:
        payload = {}
        payload["type"] = row.get("type")
        payload["value"] = float(row.get("value"))
        payload["unit"] = row.get("unit")
        payload["timestamp"] = datetime.fromisoformat(row.get("timestamp"))
        postal = row.get("postal_code")
        zone = None
        if postal:
            zones = await crud_zone.list_zones(db, 0, 1000)
            zone = next((z for z in zones if z.postal_code == postal), None)
            if not zone:
                zone = await crud_zone.create_zone(db, name=postal, postal_code=postal)
        payload["zone_id"] = zone.id if zone else None
        source_name = row.get("source") or "csv"
        sources = await crud_source.list_sources(db, 0, 1000)
        source = next((s for s in sources if s.name == source_name), None)
        if not source:
            source = await crud_source.create_source(db, source_name, None, {})
        payload["source_id"] = source.id
        ind = await crud_indicator.create_indicator(db, payload)
        created.append(ind.id)
    return {"created": created}
