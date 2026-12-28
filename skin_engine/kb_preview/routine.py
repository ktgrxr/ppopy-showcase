"""Stub RoutineEngine preserving the ControlPlane/AFA I/O contract."""
from __future__ import annotations
from typing import Any


class RoutineEngine:
    """In-memory synthetic routine engine stub."""

    def __init__(self, catalog: dict[str, dict[str, Any]] | None = None) -> None:
        self.catalog = dict(catalog or {})
