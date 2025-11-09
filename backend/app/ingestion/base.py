"""Base ingestion abstractions."""
from __future__ import annotations

import hashlib
import logging
from abc import ABC, abstractmethod
from typing import Iterable, List

from sqlalchemy.exc import IntegrityError

from ..db import session_scope
from ..models import CivicItem, ItemType

logger = logging.getLogger(__name__)


class IngestionError(RuntimeError):
    """Custom ingestion exception."""


class BaseIngestor(ABC):
    """Template for ingestion pipelines."""

    source: str
    item_type: ItemType

    def run(self) -> int:
        logger.info("Running ingestion for source=%s", self.source)
        items = list(self.fetch())
        logger.debug("Fetched %d raw items for source=%s", len(items), self.source)

        normalised = [self.normalise(item) for item in items]
        enriched = [self.enrich(item) for item in normalised]
        stored = self.persist(enriched)
        logger.info("Stored %d items for source=%s", stored, self.source)
        return stored

    @abstractmethod
    def fetch(self) -> Iterable[dict]:
        """Fetch raw items from remote source."""

    @abstractmethod
    def normalise(self, item: dict) -> dict:
        """Map raw payload to internal representation."""

    def enrich(self, item: dict) -> dict:
        from .enrichers import enrich_item

        return enrich_item(item)

    def persist(self, items: List[dict]) -> int:
        stored = 0
        with session_scope() as session:
            for payload in items:
                if "external_id" not in payload:
                    payload["external_id"] = self._generate_external_id(payload)
                payload.setdefault("source", self.source)
                payload.setdefault("item_type", self.item_type)
                payload.setdefault("raw", {})

                record = CivicItem(**payload)
                session.add(record)
                try:
                    session.flush()
                except IntegrityError:
                    session.rollback()
                    logger.debug(
                        "Duplicate detected for source=%s external_id=%s", self.source, payload["external_id"]
                    )
                    continue
                stored += 1
        return stored

    def _generate_external_id(self, payload: dict) -> str:
        signature = str(sorted(payload.items())).encode()
        return hashlib.sha256(signature).hexdigest()


__all__ = ["BaseIngestor", "IngestionError"]
