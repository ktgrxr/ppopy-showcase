"""Stub AFA v5 policy data classes and functions.

Real question trees, option sets, scoring formulas, and hold/stop conditions
are intentionally excluded from the public showcase.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import hashlib
import json
from typing import Any


@dataclass(frozen=True)
class Question:
    id: str
    text: str
    choices: tuple[str, ...] = ("option_a", "option_b", "unknown")


@dataclass(frozen=True)
class Target:
    id: str
    label: str = "synthetic"


@dataclass
class Snapshot:
    state: dict[str, Any] = field(default_factory=dict)
    complete: bool = False
    stub: bool = True


def policy_config() -> dict[str, Any]:
    return {"version": "stub-afa-v5", "production_enabled": False, "stub": True}


def fingerprint(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def snapshot_record(snapshot: Snapshot) -> dict[str, Any]:
    return {"state": dict(snapshot.state), "complete": snapshot.complete, "stub": True}


def advance(snapshot: Snapshot, answer: dict[str, Any] | None = None) -> Snapshot:
    next_state = dict(snapshot.state)
    if answer:
        next_state.update(answer)
    return Snapshot(state=next_state, complete=bool(answer), stub=True)
