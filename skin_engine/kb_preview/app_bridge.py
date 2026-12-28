"""Stub AppBridge preserving the ControlPlane/AFA document contract."""
from __future__ import annotations
import hashlib
import json
from copy import deepcopy
from typing import Any


def digest(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class AppBridge:
    """Minimal synthetic state bridge. Real domain validation is omitted."""

    def __init__(self, engine: Any = None) -> None:
        self.engine = engine

    def draft(self, items: list[dict[str, Any]]) -> dict[str, Any]:
        rows = [
            {
                "id": f"r{i}",
                "product_id": item.get("product_id", f"demo-product-{i}"),
                "schedule": item.get("schedule", "unknown"),
                "site": item.get("site", "face"),
                "frequency": item.get("frequency", "unknown"),
            }
            for i, item in enumerate(items, 1)
        ]
        return {"rows": rows, "context": {}, "confirmed": False, "stub": True}

    def confirm(self, doc: dict[str, Any]) -> dict[str, Any]:
        updated = deepcopy(doc)
        updated["confirmed"] = True
        return updated

    def edit(self, doc: dict[str, Any], edits: dict[str, Any]) -> dict[str, Any]:
        updated = deepcopy(doc)
        ctx = dict(updated.get("context", {}))
        for k, v in edits.items():
            if k.startswith("context."):
                ctx[k[len("context."):]] = v
            else:
                ctx[k] = v
        updated["context"] = ctx
        return updated
