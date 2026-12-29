"""Offline regression checks for the public example and mirror mount."""

import json
from pathlib import Path
import sys

from fastapi.testclient import TestClient
import pytest

ROOT = Path(__file__).resolve().parents[1]
AGENT_ROOT = ROOT / "courses/ai-applications/experiments/cos-agent"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(AGENT_ROOT))

from beauty_agent.contracts import TurnRequest
from tools.control_plane_preview import create_app


def test_shared_example_matches_public_turn_contract():
    payload = json.loads((AGENT_ROOT / "examples/turn.json").read_text(encoding="utf-8"))
    assert {"schema_version", "device", "message"} <= payload.keys()
    assert not {"request_id", "owned"} & payload.keys()
    parsed = TurnRequest.model_validate(payload)
    assert parsed.deployment_context == "synthetic_test"
    assert {item.product_id for item in parsed.products} == {"demo-cleanser", "demo-moisturizer"}


@pytest.fixture
def client(monkeypatch):
    # Never invoke Modal, external SLMs or Google/Weather APIs in a static route test.
    for key in ("PPOPY_SLM_BASE_URL", "PPOPY_MODAL_DEPLOYED_APP", "PPOPY_AFA_FIXTURE",
                "PPOPY_LOCAL_CATALOG_PATH", "PPOPY_RAG_INDEX_PATH", "PPOPY_RAG_LAYER2_INDEX_PATH"):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("PPOPY_INFERENCE_BACKEND", "offline")
    with TestClient(create_app()) as active:
        yield active


@pytest.mark.parametrize("state", ["ready", "held", "empty"])
def test_mirror_demo_entrypoints_and_assets(client, state):
    response = client.get(f"/mirror/?demo={state}")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "./app.mjs" in response.text
    for asset in ("app.mjs", "model.mjs", "mirror.css"):
        assert client.get(f"/mirror/{asset}").status_code == 200
    assert client.app.state.daily_service is None


def test_mirror_mount_does_not_mask_api_or_root_demo(client):
    assert client.get("/mirror", follow_redirects=False).status_code == 307
    assert client.get("/demo.html").status_code == 200
    assert client.get("/health").status_code == 200
    assert any(route.path == "/proactive/mirror/latest" for route in client.app.routes)
