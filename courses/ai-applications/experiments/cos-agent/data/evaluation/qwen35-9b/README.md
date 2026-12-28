# Qwen 3.5 9B Evaluation Metrics (Summary Only)

Numeric evaluation summary from the Qwen 3.5 9B (vLLM BF16, A100-40GB, `enable_thinking=false`) prompt & context-projection sweep. Raw model outputs, private catalog inputs, and full prompt wires are excluded from this showcase.

## Highlights (`comparison_metrics.json`)

- **Sweep runs**: 10 prompt variants × 10 synthetic multi-turn cases = **100 outputs**
- **Format compliance**: **100 / 100** (0 length truncations)
- **Automated hard guardrail pass**: **94 / 100** (10/10 on `r02_v02`, `r02_v05`, `r02_v09`, `r02_v10`)
- **Server latency (p50 / p95)**: `2.06s – 2.86s` / `3.07s – 3.84s` (HTTP client p50: `2.49s – 3.38s`)
- **Paired comparison (20 manually reviewed outputs)**: `10/10` format & guardrail pass on both `paired_literature_only` and `paired_draft_kb_comparison`
