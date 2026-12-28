"""Stub AFA environment helper. Real policy state is excluded."""
from __future__ import annotations
from typing import Any


def _environment(bridge: Any, doc: dict[str, Any]) -> dict[str, Any]:
    rows = doc.get("rows", []) if isinstance(doc, dict) else []
    names = {r["id"]: r.get("product_id", r["id"]) for r in rows if isinstance(r, dict) and "id" in r}
    return {
        "names": names,
        "plan_uses": list(names.keys()),
        "exceptions": [],
        "blocked": [],
        "stub": True,
    }
