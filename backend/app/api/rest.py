"""REST API routes."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..auth import require_api_key
from ..db import SessionLocal
from ..models import CivicItem, ItemType
from ..schemas import CivicItemRead, PaginatedResponse
from ..services.search_service import build_filters, count_for_query

router = APIRouter(prefix="/api", tags=["civic-data"], dependencies=[Depends(require_api_key)])


def get_session() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _paginate(session: Session, query, *, page: int, page_size: int) -> PaginatedResponse:
    total = count_for_query(session, query)
    result = session.execute(query.limit(page_size).offset((page - 1) * page_size))
    items = result.scalars().all()
    return PaginatedResponse(total=total, items=items)


@router.get("/items", response_model=PaginatedResponse)
def list_items(
    *,
    session: Session = Depends(get_session),
    city: Optional[str] = Query(default=None),
    state: Optional[str] = Query(default=None),
    item_type: Optional[ItemType] = Query(default=None),
    offense_type: Optional[str] = Query(default=None),
    start_date: Optional[datetime] = Query(default=None),
    end_date: Optional[datetime] = Query(default=None),
    search: Optional[str] = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
) -> PaginatedResponse:
    query = build_filters(
        session=session,
        city=city,
        state=state,
        item_type=item_type,
        offense_type=offense_type,
        start_date=start_date,
        end_date=end_date,
        search=search,
    )
    return _paginate(session, query, page=page, page_size=page_size)


@router.get("/items/{item_id}", response_model=CivicItemRead)
def get_item(*, session: Session = Depends(get_session), item_id: int) -> CivicItemRead:
    item = session.get(CivicItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.get("/search", response_model=PaginatedResponse)
def search_items(
    *,
    session: Session = Depends(get_session),
    q: str = Query(..., description="Full text search query"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
) -> PaginatedResponse:
    query = build_filters(session=session, search=q)
    return _paginate(session, query, page=page, page_size=page_size)


__all__ = ["router"]
