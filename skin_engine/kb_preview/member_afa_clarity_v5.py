"""Stub AFA v5 walker. Real question wording, order, and stop rules are excluded."""
from __future__ import annotations
from copy import deepcopy
from typing import Any


def edit(review: dict[str, Any], question_id: str, choice_id: str) -> dict[str, Any]:
    updated = deepcopy(review)
    history = list(updated.get("history", []))
    history.append({"question_id": question_id, "choice_id": choice_id})
    updated["history"] = history
    return updated


def walk(env: dict[str, Any], review: dict[str, Any], doc: dict[str, Any] | None = None):
    if isinstance(doc, dict) and isinstance(doc.get("context"), dict) and doc["context"].get("discomfort") == "current":
        return {
            "question": None,
            "judgment": {"status": "HOLD"},
            "decisions": [],
            "withheld": ["synthetic_discomfort_hold"],
            "stop_trigger": "STUB_HOLD",
            "stub": True,
        }, [], {}
    history = review.get("history", []) if isinstance(review, dict) else []
    if not history:
        result = {
            "question": {
                "id": "synthetic.demo_question",
                "text": "[Synthetic stub] Select a sample option to continue.",
                "scope": "routine",
                "choices": {
                    "option_a": "Sample option A",
                    "option_b": "Sample option B",
                    "unknown": "Unknown",
                },
            },
            "judgment": {"status": "IN_PROGRESS"},
            "decisions": [],
            "stop_trigger": None,
            "stub": True,
        }
        return result, [], {}
    result = {
        "question": None,
        "judgment": {"status": "SOLUTION_READY"},
        "decisions": [{"id": "SYN-DECISION-001", "action": "keep", "stub": True}],
        "stop_trigger": "STUB_COMPLETE",
        "stub": True,
    }
    return result, [], {}
