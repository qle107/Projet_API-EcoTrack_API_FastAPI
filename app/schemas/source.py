from pydantic import BaseModel, AnyUrl
from typing import Optional, Dict

class SourceBase(BaseModel):
    name: str
    url: Optional[AnyUrl]
    extra: Optional[Dict]

class SourceCreate(SourceBase):
    pass

class SourceRead(SourceBase):
    id: int
    class Config:
        from_attributes = True
