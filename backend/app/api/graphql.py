"""GraphQL schema using Strawberry."""
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

import strawberry
from sqlalchemy.orm import Session

from ..db import SessionLocal
from ..models import CivicItem, ItemType
from ..services.search_service import build_filters

GraphItemType = strawberry.enum(ItemType, name="ItemType")


@strawberry.type
class CivicItemType:
    id: int
    external_id: str
    source: str
    item_type: GraphItemType
    title: str
    summary: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: str
    offense_type: Optional[str]
    occurred_at: Optional[datetime]
    latitude: Optional[float]
    longitude: Optional[float]
    tags: Optional[List[str]]


@strawberry.type
class Query:
    @strawberry.field
    def items(
        self,
        info,
        city: Optional[str] = strawberry.UNSET,
        state: Optional[str] = strawberry.UNSET,
        item_type: Optional[GraphItemType] = strawberry.UNSET,
        offense_type: Optional[str] = strawberry.UNSET,
        search: Optional[str] = strawberry.UNSET,
        limit: int = 50,
        offset: int = 0,
    ) -> List[CivicItemType]:
        session: Session = SessionLocal()
        try:
            query = build_filters(
                session=session,
                city=city if city is not strawberry.UNSET else None,
                state=state if state is not strawberry.UNSET else None,
                item_type=item_type if item_type is not strawberry.UNSET else None,
                offense_type=offense_type if offense_type is not strawberry.UNSET else None,
                search=search if search is not strawberry.UNSET else None,
            )
            result = session.execute(query.limit(limit).offset(offset)).scalars().all()
            return result
        finally:
            session.close()


schema = strawberry.Schema(query=Query)


__all__ = ["schema"]
