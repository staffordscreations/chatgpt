"""Ingestion scheduling using APScheduler."""
from __future__ import annotations

import logging
from typing import Sequence

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from ..config import get_settings
from .pipelines import PIPELINES

logger = logging.getLogger(__name__)


class SchedulerService:
    """Manage recurring ingestion jobs."""

    def __init__(self, pipelines: Sequence = PIPELINES):
        self.settings = get_settings()
        self.scheduler = AsyncIOScheduler(timezone=self.settings.scheduler_timezone)
        self.pipelines = pipelines

    async def start(self) -> None:
        if not self.settings.ingestion_enabled:
            logger.warning("Ingestion disabled via settings; scheduler not started.")
            return
        for pipeline in self.pipelines:
            self.scheduler.add_job(
                pipeline.run,
                "interval",
                minutes=self.settings.ingestion_interval_minutes,
                id=pipeline.source,
                max_instances=1,
                replace_existing=True,
            )
        self.scheduler.start()
        logger.info("Scheduler started with %d pipelines", len(self.pipelines))

    async def shutdown(self) -> None:
        if self.scheduler.running:
            await self.scheduler.shutdown(wait=False)


__all__ = ["SchedulerService"]
