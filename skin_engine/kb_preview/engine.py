"""Stub PreviewEngine preserving the KBEngineAdapter I/O contract.

Real KB cards, rules, exceptions, and scoring logic are intentionally omitted
from the public portfolio showcase.
"""
from __future__ import annotations
from typing import Any


class PreviewEngine:
    """Inert stub that echoes a synthetic schema response without real rules."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.cards: dict[str, dict[str, Any]] = {
            "SYN-001": {
                "title": "Synthetic Example Card",
                "observable_inputs": ["slot.example_a"],
            }
        }
        self.rules: dict[str, list[dict[str, Any]]] = {
            "SYN-001": [{"when": {"slot.example_a": "value_a"}, "action": "keep"}]
        }
        self.variables: dict[str, dict[str, Any]] = {
            "slot.example_a": {"consumer_question_allowed": True, "type": "categorical"}
        }

    def evaluate(self, request: dict[str, Any]) -> dict[str, Any]:
        return {
            "mode": "development_preview",
            "production_enabled": False,
            "stub": True,
            "results": [],
            "questions": [],
            "note": "Stub KB evaluation: real rules are maintained privately.",
        }
