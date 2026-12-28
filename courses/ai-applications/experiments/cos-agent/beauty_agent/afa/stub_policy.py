"""Minimal AFA policy stub preserving the acquire/stop decision interface."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AFAStepStub:
    action: str  # "acquire" | "stop"
    target_slot: str | None = None
    reason: str = "synthetic_stub"


class StubAFAPolicy:
    """Inert placeholder policy: asks at most one synthetic slot, then stops."""

    def select_next(self, observed_slots: dict[str, Any]) -> AFAStepStub:
        if "slot.example_a" not in observed_slots:
            return AFAStepStub(action="acquire", target_slot="slot.example_a", reason="stub_missing_slot")
        return AFAStepStub(action="stop", target_slot=None, reason="stub_sufficient")
