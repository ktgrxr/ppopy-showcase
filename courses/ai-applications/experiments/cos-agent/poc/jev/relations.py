"""Minimal stub for PoC Jev relation anchors and result finalization."""
from __future__ import annotations
from typing import Any

SYMPTOM_ANCHORS: dict[str, str] = {
    "dryness": r"건조|당김|당겨|각질",
    "itching": r"가렵|가려|간지럽|간지러",
    "redness": r"붉|홍조|빨개",
    "stinging": r"따갑|따가|화끈|시림",
}


def finalize(result: dict[str, Any]) -> dict[str, Any]:
    """Ensure standard keys exist on a PoC extraction result dictionary."""
    result.setdefault("products", [])
    result.setdefault("symptoms", [])
    result.setdefault("clarifications", [])
    result.setdefault("usage_events", [])
    return result
