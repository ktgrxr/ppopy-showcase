"""Offline stub AFA session entrypoint using a synthetic fixture."""
from __future__ import annotations
from copy import deepcopy
import json
from pathlib import Path
from typing import Any

from skin_engine.kb_preview.app_bridge import AppBridge, digest  # noqa: F401
from skin_engine.kb_preview.member_afa import _environment
from skin_engine.kb_preview.member_afa_clarity_v5 import edit as _clarity_edit, walk
from skin_engine.kb_preview.routine import RoutineEngine

FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "afa" / "routine.json"


def edit(bridge: Any, doc: dict[str, Any], question_id: str, choice_id: str) -> dict[str, Any]:
    """Update a stub routine document with a user choice (4-arg ControlPlaneV3 contract)."""
    _ = bridge
    updated = deepcopy(doc)
    review = updated.get("afa_review")
    if not isinstance(review, dict):
        review = {"version": "stub-afa-v5", "day": "2026-01-01", "history": []}
    updated["afa_review"] = _clarity_edit(review, question_id, choice_id)
    return updated


def start(fixture: Path | str = FIXTURE):
    case = json.loads(Path(fixture).read_text(encoding="utf-8"))
    catalog = {
        item["id"]: {
            "id": item["id"],
            "name": item["name"],
            "roles": [item.get("role", "cleanser")],
            "kind": "synthetic_fixture",
            "version": "stub-1",
            "facts": {},
        }
        for item in case.get("uses", [])
    }
    bridge = AppBridge(RoutineEngine(catalog=catalog))
    doc = bridge.draft([{"product_id": item["id"], "schedule": item.get("schedule", "morning")} for item in case.get("uses", [])])
    doc = bridge.confirm(doc)
    doc["app_observations"] = {}
    doc["product_versions"] = {k: v["version"] for k, v in catalog.items()}
    doc["afa_review"] = {"version": "stub-afa-v5", "day": case.get("day", "2026-01-01"), "history": []}
    return bridge, doc


def assess(bridge: Any, doc: dict[str, Any]):
    env = _environment(bridge, doc)
    return walk(env, doc["afa_review"], doc=doc)[0:2]
