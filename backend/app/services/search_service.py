"""Search utilities for civic items."""
from __future__ import annotations

from datetime import datetime
from typing import Optional, Tuple

from sqlalchemy import Select, and_, func, or_, select
from sqlalchemy.orm import Session

from ..models import CivicItem, ItemType


def build_filters(
    *,
    session: Session,
    city: Optional[str] = None,
    state: Optional[str] = None,
    item_type: Optional[ItemType] = None,
    offense_type: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    search: Optional[str] = None,
) -> Select:
    query = select(CivicItem)
    conditions = []

    if city:
        conditions.append(func.lower(CivicItem.city) == city.lower())
    if state:
        conditions.append(func.lower(CivicItem.state) == state.lower())
    if item_type:
        conditions.append(CivicItem.item_type == item_type)
    if offense_type:
        conditions.append(func.lower(CivicItem.offense_type) == offense_type.lower())
    if start_date:
        conditions.append(CivicItem.occurred_at >= start_date)
    if end_date:
        conditions.append(CivicItem.occurred_at <= end_date)
    if search:
        wildcard = f"%{search.lower()}%"
        conditions.append(
            or_(
                func.lower(CivicItem.title).like(wildcard),
                func.lower(CivicItem.summary).like(wildcard),
                func.lower(func.coalesce(CivicItem.offense_type, "")).like(wildcard),
            )
        )

    if conditions:
        query = query.where(and_(*conditions))
    query = query.order_by(CivicItem.occurred_at.desc().nullslast(), CivicItem.created_at.desc())
    return query


def count_for_query(session: Session, query: Select) -> int:
    selectable = query.with_only_columns(CivicItem.id).order_by(None).subquery()
    return session.execute(select(func.count()).select_from(selectable)).scalar_one()


__all__ = ["build_filters", "count_for_query"]
