"""In-memory synthetic catalog stub replacing the private product catalog."""
from __future__ import annotations
import hashlib
from pathlib import Path
from typing import Any

from skin_engine.kb_preview.app_bridge import AppBridge
from skin_engine.kb_preview.routine import RoutineEngine

DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parents[1] / "KB" / "synthetic_schema_example.json"


def _stub_ver(pid: str) -> str:
    return hashlib.sha256(f"synthetic:{pid}".encode("utf-8")).hexdigest()


SYNTHETIC_PRODUCTS: tuple[dict[str, Any], ...] = (
    {"id": "demo-cleanser-01", "name": "Synthetic Gel Cleanser", "display_category": "cleanser", "roles": ["cleanser"], "formula_status": "usable", "version": _stub_ver("demo-cleanser-01")},
    {"id": "demo-toner-01", "name": "Synthetic Hydrating Toner", "display_category": "toner", "roles": ["moisturizer"], "formula_status": "usable", "version": _stub_ver("demo-toner-01")},
    {"id": "demo-lotion-01", "name": "Synthetic Barrier Lotion", "display_category": "lotion", "roles": ["moisturizer"], "formula_status": "usable", "version": _stub_ver("demo-lotion-01")},
    {"id": "demo-cream-01", "name": "Synthetic Moisture Cream", "display_category": "cream", "roles": ["moisturizer"], "formula_status": "usable", "version": _stub_ver("demo-cream-01")},
    {"id": "demo-sunscreen-01", "name": "Synthetic Daily Sunscreen", "display_category": "sunscreen", "roles": ["sunscreen"], "formula_status": "usable", "version": _stub_ver("demo-sunscreen-01")},
)


class StubCatalog:
    """Minimal catalog interface backed solely by synthetic placeholder items."""

    def __init__(self, catalog_root: Path | None = None) -> None:
        self.catalog_root = catalog_root or DEFAULT_CATALOG_ROOT
        self.version = _stub_ver("synthetic-catalog-v1")
        self.products = {p["id"]: dict(p) for p in SYNTHETIC_PRODUCTS}

    def search(self, q: str = "", category: str = "") -> dict[str, Any]:
        ql = q.strip().lower()
        items = [
            p for p in self.products.values()
            if (not category or p["display_category"] == category)
            and (not ql or ql in p["name"].lower() or ql in p["id"].lower())
        ]
        return {"items": items, "total": len(items), "stub": True}

    def start(self, selections: list[Any], goal: str = "review"):
        selected = {s.product_id: self.products[s.product_id] for s in selections if s.product_id in self.products}
        bridge = AppBridge(RoutineEngine(catalog=selected))
        doc = bridge.draft([{"product_id": s.product_id, "schedule": s.schedule} for s in selections])
        doc = bridge.confirm(doc)
        doc["preview_catalog"] = True
        doc["app_observations"] = {}
        doc["product_versions"] = {pid: p["version"] for pid, p in selected.items()}
        doc["afa_review"] = {"version": "stub-afa-v5", "day": "2026-01-01", "history": []}
        return bridge, doc


Catalog = StubCatalog
