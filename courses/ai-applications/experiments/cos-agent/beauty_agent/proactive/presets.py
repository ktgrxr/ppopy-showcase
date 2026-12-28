"""Synthetic routine presets for standalone Daily Briefing testing."""
from __future__ import annotations
from typing import Any

DAILY_PRESETS: tuple[dict[str, Any], ...] = (
    {
        "id": "synthetic_daily_basic",
        "label": "합성 데일리 기본 루틴",
        "description": "가상 클렌저 · 가상 로션 · 가상 선크림",
        "handoff_summary": "합성 정상 시나리오",
        "expected_mode": "solution",
        "goal": "review",
        "steps": (
            {"category": "cleanser", "schedule": "evening"},
            {"category": "lotion", "schedule": "both"},
            {"category": "sunscreen", "schedule": "morning"},
        ),
    },
    {
        "id": "synthetic_hold_case",
        "label": "합성 보류 확인 루틴",
        "description": "가상 토너 · 가상 크림",
        "handoff_summary": "합성 보류(HOLD) 시나리오",
        "expected_mode": "hold",
        "goal": "review",
        "steps": (
            {"category": "toner", "schedule": "evening"},
            {"category": "cream", "schedule": "evening"},
        ),
    },
)


def list_presets(catalog: Any = None) -> list[dict[str, Any]]:
    return [
        {
            "id": p["id"],
            "label": p["label"],
            "description": p["description"],
            "handoff_summary": p["handoff_summary"],
            "expected_mode": p["expected_mode"],
            "steps": [dict(s) for s in p["steps"]],
        }
        for p in DAILY_PRESETS
    ]


async def seed_preset_session(
    hub: Any,
    catalog: Any,
    preset_id: str,
    request_id: str,
) -> dict[str, Any]:
    """Seed a synthetic preset routine session for offline preview testing."""
    preset = next((p for p in DAILY_PRESETS if p["id"] == preset_id), None)
    if preset is None:
        raise ValueError(f"unknown_preset:{preset_id}")
    products = list(getattr(catalog, "products", {}).values())
    by_cat = {p.get("display_category"): p for p in products}
    selections = []
    for step in preset["steps"]:
        item = by_cat.get(step["category"]) or (products[0] if products else None)
        if item is not None:
            selections.append(
                type("Selection", (), {
                    "product_id": item["id"],
                    "version": item["version"],
                    "schedule": step["schedule"],
                })()
            )
    if not selections:
        raise ValueError("preset_catalog_empty")
    if hasattr(hub, "start"):
        return await hub.start(
            request_id=request_id,
            selections=selections,
            goal=preset.get("goal", "review"),
        )
    return {"request_id": request_id, "preset_id": preset_id, "status": "seeded_stub"}
