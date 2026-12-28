"""Deterministic, bounded query construction; no LLM, I/O, or KB judgments.

Note: Real KB field label mappings are replaced with generic placeholders for
the public portfolio showcase.
"""
from __future__ import annotations
import json
from collections.abc import Mapping, Sequence
from beauty_agent.contracts import ObservationSlot

LABELS: dict[str, str] = {
    "slot.site": "사용 부위",
    "slot.skin_state": "피부 건조",
    "routine.goal": "루틴 목표",
    "context.review_goal": "확인하려는 내용",
    "weather.humidity_pct": "오늘의 습도",
    "weather.temperature_c": "오늘의 기온",
    "weather.uv_index_max": "오늘의 최고 UV 지수",
    "weather.precipitation_probability": "오늘의 강수 확률",
    "schedule.outdoor_window": "일정 기반 야외 활동 시간대",
    "schedule.activity_hint": "일정 기반 활동 추정",
}
ALLOWED_PREFIXES = (
    "method.", "skin.", "weather.", "schedule.", "routine.",
    "context.", "slot.", "constraints.", "symptom.", "dose.", "lifestyle.",
)
PRODUCT_FIELDS = ("product_type", "label_guidance", "ingredients", "broad_spectrum", "spf", "pa")


def build_query(
    confirmed_observations: Mapping[str, ObservationSlot],
    product_evidence: Sequence[Mapping[str, object]],
    *,
    max_chars: int = 2000,
) -> str:
    if not 1 <= max_chars <= 8000:
        raise ValueError("max_chars must be in [1, 8000]")
    parts: list[str] = []
    for key, obs in sorted(confirmed_observations.items()):
        _, _, field = key.rpartition("|")
        field = field.partition(":")[0]
        if field == "routine.prior_solution_guidance":
            continue
        if field not in LABELS and not field.startswith(ALLOWED_PREFIXES):
            continue
        label = LABELS.get(field, field)
        if obs.state in {"unknown", "not_asked", "declined", "conflicting"}:
            parts.append(f"{label}: 미확인 ({obs.state})")
        elif obs.state == "known" and (obs.confirmed_by_user or (
            field.startswith(("weather.", "schedule.")) and obs.source == "automated_extraction"
        )):
            value = json.dumps(obs.value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            parts.append(f"{label}: {value}")
    for product in product_evidence:
        if product.get("status") != "verified":
            parts.append("제품 표시·버전: 미확인")
            continue
        for key in PRODUCT_FIELDS:
            value = product.get(key)
            if value is not None:
                parts.append(f"제품 {key}: {json.dumps(value, ensure_ascii=False, sort_keys=True)}")
    selected: list[str] = []
    size = 0
    for part in parts:
        if size + len(part) + 2 > max_chars:
            continue
        selected.append(part)
        size += len(part) + 2
    return "; ".join(selected)
