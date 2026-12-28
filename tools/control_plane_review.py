"""Thin ReviewHub wrapper preserving the ControlPlane preview interface.

Real KB/AFA review routing, hold triggers, and iOS bridge replay are excluded.
"""
from __future__ import annotations
from typing import Any


class ReviewHub:
    """Pass-through showcase hub wrapping ControlPlaneV3 without private rules."""

    def __init__(self, hub: Any) -> None:
        self.hub = hub

    def get_session_snapshot(self, request_id: str) -> Any:
        return self.hub.get_session_snapshot(request_id)

    async def handle_turn(self, payload: Any) -> Any:
        return await self.hub.handle_turn(payload)

    def __getattr__(self, name: str) -> Any:
        return getattr(self.hub, name)
