"""Pydantic schemas for API responses."""
from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from .models import ItemType


class CivicItemBase(BaseModel):
    external_id: str
    source: str
    item_type: ItemType
    title: str
    summary: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: str = "USA"
    offense_type: Optional[str] = None
    occurred_at: Optional[datetime] = None
    latitude: Optional[float] = Field(default=None, ge=-90, le=90)
    longitude: Optional[float] = Field(default=None, ge=-180, le=180)
    tags: Optional[List[str]] = None
    raw: Dict[str, Any] = Field(default_factory=dict)


class CivicItemCreate(CivicItemBase):
    pass


class CivicItemRead(CivicItemBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class PaginatedResponse(BaseModel):
    total: int
    items: List[CivicItemRead]


__all__ = ["CivicItemCreate", "CivicItemRead", "PaginatedResponse"]
