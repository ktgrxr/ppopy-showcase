"""Neutralized NLU schema stub preserving public validation structure."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DEFAULT_KB_SEED_PATH = (
    Path(__file__).resolve().parents[4] / "KB" / "synthetic_schema_example.json"
)


@dataclass(frozen=True)
class Whitelist:
    variable_ids: frozenset[str] = frozenset({"slot.example_a", "slot.example_b"})
    variable_value_types: dict[str, str] = field(
        default_factory=lambda: {"slot.example_a": "categorical", "slot.example_b": "string"}
    )
    symptoms: frozenset[str] = frozenset({"symptom_a", "symptom_b"})
    topics: frozenset[str] = frozenset({"topic_a", "topic_b"})


def load_whitelist() -> Whitelist:
    """Return a synthetic placeholder whitelist (real KB seed is excluded)."""
    return Whitelist()


def load_nlu_whitelist(kb_seed_path: Path | None = None) -> Whitelist:
    """Compatibility alias returning the synthetic placeholder whitelist."""
    _ = kb_seed_path
    return load_whitelist()


def verify_nlu_extraction(
    extraction: Any,
    *,
    request: Any = None,
    whitelist: Whitelist | None = None,
) -> None:
    """Stub Stage 3 verifier checking extracted slot/symptom IDs against whitelist."""
    _ = request
    wl = whitelist or load_whitelist()
    for slot in getattr(extraction, "slot_candidates", ()) or ():
        vid = getattr(slot, "variable_id", None)
        if vid and wl.variable_ids and vid not in wl.variable_ids:
            raise ValueError(f"unknown_variable_id:{vid}")
    for sym in getattr(extraction, "symptom_candidates", ()) or ():
        sid = getattr(sym, "symptom", None)
        if sid and wl.symptoms and sid not in wl.symptoms:
            raise ValueError(f"unknown_symptom:{sid}")
