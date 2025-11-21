from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict

class IndicatorBase(BaseModel):
    source_id: Optional[int]
    type: str
    value: float
    unit: str
    timestamp: datetime
    zone_id: Optional[int]
    extra: Optional[Dict]

class IndicatorCreate(IndicatorBase):
    pass

class IndicatorRead(IndicatorBase):
    id: int
    class Config:
        from_attributes = True
