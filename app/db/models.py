from datetime import datetime

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON, Text
from sqlalchemy.orm import relationship
from app.db.base import Base
from sqlalchemy import Enum
from app.models.enums import UserRole

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(
        Enum(UserRole, name="user_role_enum"),
        default=UserRole.user,
        nullable=False
    )
    is_active = Column(Boolean, default=True, nullable=False)  # <-- add this
    created_at = Column(DateTime, default=datetime.now(), nullable=False)

class Zone(Base):
    __tablename__ = "zones"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    postal_code = Column(String, index=True)
    geom = Column(Text, nullable=True)

class Source(Base):
    __tablename__ = "sources"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    url = Column(String, nullable=True)
    extra = Column(JSON, nullable=True)

class Indicator(Base):
    __tablename__ = "indicators"
    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("sources.id"), nullable=True)
    type = Column(String, index=True, nullable=False)
    value = Column(Float, nullable=False)
    unit = Column(String, nullable=False)
    timestamp = Column(DateTime, index=True, nullable=False)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=True)
    extra = Column(JSON, nullable=True)

    source = relationship("Source", lazy="joined")
    zone = relationship("Zone", lazy="joined")
