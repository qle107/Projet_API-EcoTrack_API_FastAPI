from pydantic import BaseModel
from typing import Optional

class ZoneBase(BaseModel):
    name: str
    postal_code: Optional[str]
    geom: Optional[str]

class ZoneCreate(ZoneBase):
    pass

class ZoneRead(ZoneBase):
    id: int
    class Config:
        from_attributes = True
