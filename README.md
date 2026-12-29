<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/branding/ppopy-wordmark-white.svg">
  <img src="assets/branding/ppopy-wordmark-blue.svg" alt="ppopy" width="220">
</picture>

# Skincare routine support, at home · Portfolio Showcase

**A focused routine check in the app. A daily briefing on the mirror.**

ppopy helps people review the skincare products they already use. The iPhone app checks the products and their order, asks follow-up questions when an answer could change the guidance, and lets the user approve any changes.

Each day, ppopy automatically takes the weather forecast and activity cues from a connected calendar into account. The paired smart mirror shows how to adapt the day's skincare to those conditions while keeping the approved routine's goals and sequence intact.

> Hanyang University · CSE 406 Software Engineering & ITE 351 AI & Applications · 2026
>
> **Showcase scope:** This repository preserves the core engineering codebase (`ControlPlaneV3`, two-tier Reference RAG, SLM client & guardrails, Proactive Daily/Mirror service, Modal serving code, and UI shell) while **replacing the private KB, AFA policy, and product catalog with neutralized I/O stubs** and **removing the private AWS/iOS operational backend**.

## Project links

| Resource | What you’ll find |
| --- | --- |
| [Offline browser demo](demo/demo.html) | Standalone synthetic routine check & smart mirror preview (zero server/network calls). |
| [Contributions & team roles](CONTRIBUTIONS.md) | Team member roles, responsibilities, and representative PRs from the original project. |
| [Qwen3.5-9B final evaluation](courses/ai-applications/experiments/cos-agent/data/evaluation/qwen35-9b/README.md) | Aggregate-only Epoch 1/2 evaluation, runtime conditions and known limitations; no raw answers or product inputs. |
| [Original commit & PR ledger](PROJECT-HISTORY.md) | Sanitized text summary of the original 335 commits and 72 PRs (no private objects included). |
| [Original private repository](https://github.com/rnehdud/ppopy) | Private full repository (access restricted; contains operational backend, KB/AFA, and full paper/media). |

## What changed from the original `ppopy` repository

| Area | Original (`rnehdud/ppopy`) | This Showcase (`ppopy-showcase`) |
| --- | --- | --- |
| **AI Control Plane & runtime** | Full `ControlPlaneV3` orchestration & FastAPI wrapper | **Preserved** (`beauty_agent/control_plane*.py`, `v3_contracts.py`, `actions*.py`) |
| **Two-tier Reference RAG** | Full parser, BM25/FAISS index, Qwen embed/rerank + real corpus | **Code preserved** (`beauty_agent/rag/`); real corpus replaced with synthetic example markdown |
| **SLM, Guardrail & Modal serving** | OpenAI-compatible client, `HardSafetyGuardrail`, Modal vLLM setup | **Preserved** (`beauty_agent/slm/`, `beauty_agent/guardrail/`, `deploy/`) |
| **Proactive Daily & Mirror backend** | Weather, Google Calendar hints, TTL cache, briefing service | **Preserved** (`beauty_agent/proactive/`); presets replaced with synthetic scenarios |
| **KB · AFA · Product Catalog** | 60-card KB rules, AFA v5 policy, 2,929–3,225 product catalog | **Neutralized stubs** (`skin_engine/`, `KB/`, `tools/control_plane_catalog.py`) preserving I/O contracts only |
| **AWS / iOS operational backend** | `app-integration/`, `app-snapshot/`, Lambda/Aurora/Auth | **Excluded** (no production endpoints, credentials, DB schemas, or deployment IDs) |
| **Papers, slides, photos & raw data** | Final PDF/PPTX, gallery images, v67/QLoRA datasets | **Excluded** (referenced via text-only history ledger) |
| **Git history** | 335 commits · 72 PRs (contains private assets) | **Clean history** + sanitized [PROJECT-HISTORY.md](PROJECT-HISTORY.md) |

## Product flow and core capabilities

From product confirmation to a daily briefing, ppopy keeps the review in the app and puts the result where the user follows the routine.

[![ppopy routine check, optional Google Calendar lookup, and daily briefing on the smart mirror](assets/branding/ppopy-product-flow.svg)](assets/branding/ppopy-product-flow.svg)

| Capability | Implementation in this showcase |
| --- | --- |
| **Routine review · KB Stub** | Original `KBEngineAdapter` contract wired to a neutralized [`skin_engine/kb_preview/`](skin_engine/kb_preview/) stub and [synthetic schema example](KB/synthetic_schema_example.json). |
| **Focused follow-ups · AFA Stub** | Control plane pause/resume turn loop preserved; real AFA v5 policy replaced with a fixed synthetic question flow in [`skin_engine/dev_afa/`](skin_engine/dev_afa/) and [`tools/afa_preview.py`](tools/afa_preview.py). |
| **Source retrieval · Two-tier Reference RAG** | Full retrieval pipeline ([`beauty_agent/rag/`](courses/ai-applications/experiments/cos-agent/beauty_agent/rag/)) using Hash/BM25 fallback by default and Qwen embeddings + FAISS + reranker when configured. |
| **Guidance generation · SLM and Guardrail** | [`OpenAICompatSLMClient`](courses/ai-applications/experiments/cos-agent/beauty_agent/slm/openai_compat_client.py), [`HardSafetyGuardrail`](courses/ai-applications/experiments/cos-agent/beauty_agent/guardrail/hard_guardrail.py), and deterministic fallback. |
| **Proactive Daily and Mirror** | [`beauty_agent/proactive/`](courses/ai-applications/experiments/cos-agent/beauty_agent/proactive/) combines weather forecasts, optional calendar activity hints, and TTL caching for daily mirror briefings. |

## System architecture and engineering invariants

[![ppopy system architecture](courses/software-engineering/architecture/ppopy-system-notion.svg)](courses/software-engineering/architecture/ppopy-system-notion.svg)

- **Deterministic-first control plane.** The choice fast path bypasses NLU for structured replies. The control plane evaluates the AFA/KB boundary locally before deciding whether to invoke RAG and the SLM.
- **Hard SLM–KB decoupling.** [`SLMRequest`](courses/ai-applications/experiments/cos-agent/beauty_agent/v3_contracts.py) rejects undeclared fields with `extra="forbid"`, including `kb_judgments`. The `allowed_evidence_refs` allowlist limits citations. [`HardSafetyGuardrail`](courses/ai-applications/experiments/cos-agent/beauty_agent/guardrail/hard_guardrail.py) validates output before delivery, with a deterministic fallback on failure.
- **Two-tier RAG and dual model serving.** The [RAG pipeline](courses/ai-applications/experiments/cos-agent/beauty_agent/rag/) separates Tier 1 routine references from explicitly scoped Tier 2 regulatory/safety references. The [Modal/vLLM serving setup](courses/ai-applications/experiments/cos-agent/deploy/control-plane-modal.env.example) supports scale-to-zero and separates Solution/Hold from Daily Briefing.
- **Clean AWS/Control-Plane separation.** The AWS operational layer (API Gateway, Lambda, Aurora PostgreSQL, auth, persistence) is excluded from this showcase; `ControlPlaneV3` runs purely in Python using JSON inputs and synthetic stubs.

## Tech stack

| Area | Stack |
| --- | --- |
| **Client** | React and Capacitor for the iPhone app (excluded from showcase; standalone offline preview in `demo/demo.html`). Raspberry Pi 4, DietPi, and Chromium kiosk for the smart mirror (`smart-mirror/`, `pi-runtime/`). |
| **Cloud and database (private)** | AWS API Gateway, Lambda, and Aurora PostgreSQL via the RDS Data API (excluded from showcase). |
| **AI core and RAG** | Python, FastAPI, Pydantic, Qwen3-Embedding-0.6B, FAISS, and Qwen3-Reranker-0.6B (KB/AFA neutralized to stubs). |
| **Model serving** | Qwen3.5-9B base and QLoRA variants served with vLLM on Modal (`deploy/`). |
| **External APIs** | Open-Meteo for forecasts, Google Calendar for optional activity signals, and OpenAI-compatible HTTP endpoints. |

## Repository map

| Entry point | What it contains |
| --- | --- |
| [`beauty_agent/`](courses/ai-applications/experiments/cos-agent/beauty_agent/) | Control plane, RAG, SLM client, output guardrail, proactive runtime, and generic RL/AFA adapters. |
| [`deploy/`](courses/ai-applications/experiments/cos-agent/deploy/) | Modal inference/serving code and environment variable template. |
| [`poc/jev/`](courses/ai-applications/experiments/cos-agent/poc/jev/) | Kiwi morpheme-based semantic unit segmenter and feature extraction experiments. |
| [`scripts/`](courses/ai-applications/experiments/cos-agent/scripts/) | Generic RAG indexing/export and QLoRA token/validation utilities. |
| [`skin_engine/`](skin_engine/) & [`KB/`](KB/README.md) | Neutralized KB/AFA stubs preserving original I/O contracts + synthetic schema example. |
| [`tools/`](tools/) | Preview, approval, and synthetic stub catalog wiring utilities. |
| [`smart-mirror/`](smart-mirror/) & [`pi-runtime/`](pi-runtime/) | Smart mirror display UI and Raspberry Pi 4 / DietPi kiosk runtime configs. |
| [`training/qlora_v3/`](courses/ai-applications/experiments/cos-agent/training/qlora_v3/) | QLoRA training/evaluation scripts and numeric benchmark summaries (raw datasets/outputs excluded). |
| [`demo/demo.html`](demo/demo.html) | Standalone offline browser demo using synthetic data only. |
| [`assets/branding/`](assets/branding/) & [`architecture/`](courses/software-engineering/architecture/) | ppopy wordmarks, logos, product flow SVG, and system architecture diagrams. |

## Scope

This showcase keeps `development_preview` with `production_enabled=false`. All KB rules, AFA question policies, product catalog entries, and operational backend integrations are either removed or neutralized into synthetic stubs.
ppopy provides non-clinical cosmetic routine guidance and does not diagnose skin conditions.

<a name="teams"></a>

## Team

Department of Information Systems, Hanyang University

| Team member | Project contribution | Course | GitHub |
| --- | --- | --- | --- |
| Doyeong Koo | Product Planning, KB, Rule-Based AFA v5, iOS/Backend, Catalog, RAG Corpus & Paper | CSE 406 · ITE 351 | [@rnehdud](https://github.com/rnehdud) |
| Takgeon Kang | AI System Architecture & Agent Runtime | CSE 406 · ITE 351 | [@ktgrxr](https://github.com/ktgrxr) |
| Geonil Won | SLM Fine-Tuning & Smart Mirror Integration | CSE 406 · ITE 351 | [@secondlinger](https://github.com/secondlinger) |
