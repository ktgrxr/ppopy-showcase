"""Local preview FastAPI entrypoint wiring standalone demo UI to stubbed ControlPlaneV3."""
from __future__ import annotations

import argparse
import mimetypes
from pathlib import Path
import sys
from typing import Literal

from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

ROOT = Path(__file__).resolve().parents[1]
AGENT_ROOT = ROOT / "courses/ai-applications/experiments/cos-agent"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(AGENT_ROOT))

from beauty_agent.weather import WeatherRegion
from tools.control_plane_catalog import StubCatalog
from tools.control_plane_review import ReviewHub


class CatalogSelection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    product_id: str = Field(min_length=1, max_length=160)
    version: str = Field(pattern=r"^[0-9a-f]{64}$")
    schedule: Literal["morning", "evening", "both"]


class PurposeStart(BaseModel):
    model_config = ConfigDict(extra="forbid")
    request_id: str = Field(min_length=1, max_length=120)
    weather_region: WeatherRegion | None = None
    goal: Literal["review", "comfort", "combination", "detail"] = "review"
    products: list[CatalogSelection] | None = Field(default=None, min_length=1, max_length=12)
    deployment_context: Literal["synthetic_test"] = "synthetic_test"


def load_local_env(path: Path | None = None) -> dict[str, str]:
    """Load key=value pairs from an optional local env file without overriding os.environ."""
    env_path = path or (ROOT / ".env")
    if not env_path.is_file():
        return {}
    loaded: dict[str, str] = {}
    for raw in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        loaded[key.strip()] = val.strip().strip('"').strip("'")
    return loaded


def create_app(hub=None, *, catalog=None, daily_service=None):
    mimetypes.init()
    mimetypes.add_type("text/javascript", ".mjs")
    from beauty_agent.control_plane_api import build_hub_from_env, create_control_plane_app
    from beauty_agent.proactive.api import install_daily_routes
    from beauty_agent.v3_contracts import RuntimeTurnRequestV3, RuntimeTurnResponseV3

    active_catalog = catalog if catalog is not None else StubCatalog()
    runtime_hub = ReviewHub(hub if hub is not None else build_hub_from_env())
    app = create_control_plane_app(runtime_hub)
    install_daily_routes(app, runtime_hub, service=daily_service, catalog=active_catalog)

    @app.get("/preview/catalog")
    async def search_catalog(q: str = "", category: str = ""):
        if len(q) > 120 or category not in ("", "toner", "serum", "cream", "lotion", "sunscreen", "cleanser", "moisturizer"):
            return JSONResponse(status_code=422, content={"error": {"code": "invalid_search"}})
        return active_catalog.search(q, category)

    @app.post("/preview/start", response_model=RuntimeTurnResponseV3)
    async def start_with_purpose(payload: PurposeStart):
        if runtime_hub.get_session_snapshot(payload.request_id) is not None:
            return JSONResponse(status_code=409, content={"error": {"code": "session_exists"}})
        return await runtime_hub.handle_turn(
            RuntimeTurnRequestV3(request_id=payload.request_id, weather_region=payload.weather_region)
        )

    mirror_dir = ROOT / "smart-mirror"
    if mirror_dir.is_dir():
        @app.get("/mirror", include_in_schema=False)
        async def mirror_entry():
            # The root static mount otherwise consumes the slashless path as a 404.
            return RedirectResponse(url="/mirror/", status_code=307)

        app.mount("/mirror", StaticFiles(directory=str(mirror_dir), html=True), name="smart-mirror-ui")

    static_dir = ROOT / "demo"
    if static_dir.is_dir():
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="demo-ui")
    return app


def main() -> None:
    import uvicorn
    parser = argparse.ArgumentParser(description="Run stubbed ppopy preview locally.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=4188)
    args = parser.parse_args()
    uvicorn.run(create_app(), host=args.host, port=args.port)


if __name__ == "__main__":
    main()
