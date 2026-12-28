"""Stub v5 adapter preserving module import compatibility."""
from __future__ import annotations
from typing import Any


def adapt(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {"stub": True, "actions": []}
