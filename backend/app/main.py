"""FastAPI application entrypoint."""
from __future__ import annotations

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter

from .api.rest import router as rest_router
from .api.graphql import schema
from .config import get_settings
from .db import init_db
from .ingestion.scheduler import SchedulerService

logger = logging.getLogger(__name__)
settings = get_settings()

app = FastAPI(title="Civic Data Platform", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rest_router)

if settings.enable_graphql:
    graphql_app = GraphQLRouter(schema)
    app.include_router(graphql_app, prefix="/graphql")

scheduler = SchedulerService()


@app.on_event("startup")
async def on_startup() -> None:
    logging.basicConfig(level=settings.log_level)
    init_db()
    await scheduler.start()
    logger.info("Application startup complete")


@app.on_event("shutdown")
async def on_shutdown() -> None:
    await scheduler.shutdown()
    logger.info("Application shutdown complete")


@app.get("/healthz")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}


__all__ = ["app"]
