"""Stub behavior guidance projection. Real rule mappings are excluded."""
from __future__ import annotations
from typing import Any


def policy() -> dict[str, Any]:
    return {"version": "stub-v1", "production_enabled": False, "stub": True}


def project(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {"actions": [], "holds": [], "stub": True}
