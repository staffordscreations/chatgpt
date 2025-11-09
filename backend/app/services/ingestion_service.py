"""Utilities to trigger ingestion pipelines programmatically."""
from __future__ import annotations

import logging
from typing import Sequence

from ..ingestion.pipelines import PIPELINES

logger = logging.getLogger(__name__)


def run_all_pipelines(pipelines: Sequence = PIPELINES) -> int:
    """Run all ingestion pipelines sequentially."""

    total = 0
    for pipeline in pipelines:
        try:
            total += pipeline.run()
        except Exception as exc:  # noqa: BLE001
            logger.exception("Pipeline %s failed: %s", pipeline.source, exc)
    return total


__all__ = ["run_all_pipelines"]
