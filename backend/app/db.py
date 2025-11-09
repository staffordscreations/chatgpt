"""Database session utilities."""
from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, scoped_session, sessionmaker

from .config import get_settings


Base = declarative_base()
_SessionLocal: scoped_session | None = None
_engine = None


def _configure_engine():
    global _engine, _SessionLocal
    settings = get_settings()
    if _engine is None or str(_engine.url) != settings.database_url:
        if _engine is not None:
            _engine.dispose()
        _engine = create_engine(settings.database_url, future=True, pool_pre_ping=True)
        _SessionLocal = scoped_session(sessionmaker(bind=_engine, autoflush=False, autocommit=False))
    return _engine


def get_session_factory() -> scoped_session:
    _configure_engine()
    assert _SessionLocal is not None
    return _SessionLocal


SessionLocal = get_session_factory()


def init_db() -> None:
    engine = _configure_engine()
    from . import models  # noqa: F401

    Base.metadata.create_all(bind=engine)


@contextmanager
def session_scope() -> Iterator[Session]:
    factory = get_session_factory()
    session = factory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


__all__ = ["Base", "SessionLocal", "init_db", "session_scope", "get_session_factory"]
