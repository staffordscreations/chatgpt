"""Database models."""
from __future__ import annotations

import enum
from datetime import datetime
from typing import Any, Dict, Optional

from sqlalchemy import JSON, Column, DateTime, Enum, Float, Index, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from .db import Base


class ItemType(str, enum.Enum):
    """Supported civic data item types."""

    NEWS = "news"
    INCIDENT_REPORT = "incident_report"
    CASE_FILING = "case_filing"


class CivicItem(Base):
    """Unified schema for public safety data."""

    __tablename__ = "civic_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    external_id: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    source: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    item_type: Mapped[ItemType] = mapped_column(Enum(ItemType), index=True, nullable=False)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(255), index=True)
    state: Mapped[Optional[str]] = mapped_column(String(255), index=True)
    country: Mapped[str] = mapped_column(String(255), default="USA")
    offense_type: Mapped[Optional[str]] = mapped_column(String(255), index=True)
    occurred_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), index=True)
    latitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    tags: Mapped[Optional[list[str]]] = mapped_column(JSON().with_variant(JSONB, "postgresql"), nullable=True)
    raw: Mapped[Dict[str, Any]] = mapped_column(JSON().with_variant(JSONB, "postgresql"), default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    __table_args__ = (
        Index("ix_civic_items_source_external_id", "source", "external_id", unique=True),
        Index("ix_civic_items_occurrence", "occurred_at", "city"),
    )


__all__ = ["CivicItem", "ItemType"]
