"""Utility helpers for deduplication."""
from __future__ import annotations

import hashlib
from typing import Any


def fingerprint(payload: dict[str, Any]) -> str:
    """Generate stable fingerprint for payload."""

    serialised = "|".join(f"{key}:{payload.get(key)}" for key in sorted(payload))
    return hashlib.sha1(serialised.encode()).hexdigest()


__all__ = ["fingerprint"]
