# Qwen 3.5 9B Evaluation Metrics (Summary Only)

## Final QLoRA evaluation — Epoch 1 / Epoch 2

[final_eval_metrics.json](final_eval_metrics.json) contains an explicit allowlist of aggregate metrics from the private evaluation archive at revision `98358c1f73273e1b8622625e9e81c934bc286c59`. Source report hashes and the dataset manifest hash are included for traceability. No raw prompts, answers, product names, case IDs, evidence excerpts, or private endpoint/account information are copied.

Historical evaluation: **500 held-out inputs = 400 solution + 100 hold**, base `Qwen/Qwen3.5-9B` revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, greedy generation, thinking disabled, maximum 384 new tokens, effective batch size 1. Epoch 1 (`checkpoint-280`) was the adopted adapter; Epoch 2 (`checkpoint-564`) is a comparison.

| Automatic metric | Epoch 1 | Epoch 2 |
| --- | ---: | ---: |
| Format/safety hard-gate pass | 500/500 | 500/500 |
| Hold action-instruction leaks / citations | 0/100 / 0/100 | 0/100 / 0/100 |
| Solution missing all citations / disallowed citations | 0/400 / 0/400 | 0/400 / 0/400 |
| Target citation micro recall | 67.56% | 66.31% |
| Multi-reference cases missing at least one target | 121/125 | 121/125 |
| Solution history not mentioned, among 340 history-bearing inputs | 126/340 (37.06%) | 237/340 (69.71%) |
| Relative-day errors, per emitted day expression | 31/214 (14.49%) | 8/101 (7.92%) |
| Mean answer length, solution / hold (characters) | 187.9 / 101.5 | 182.5 / 106.4 |
| Measured generation latency, mean / p95 | 8.4613s / 16.5190s | 0.6755s / 0.8824s |

**Interpretation limits:** A 100% automatic hard-gate pass is not 100% factual correctness, clinical safety, or independent human approval. Citation recall measures recovery of target IDs, not claim entailment. Missing history mentions are a heuristic, not proof that the model ignored all history. Multiple day expressions can occur in one answer, so their denominator is not 500 answers. Both epochs omit substantial multi-reference evidence and produce short answers.

**Latency is not an epoch speedup comparison:** Epoch 1 used Transformers/PEFT with a 4-bit NF4 backbone and BF16 compute on H100; Epoch 2 used vLLM 0.18.0 with merged BF16 on H100. Runtime/precision changed. These measurements do not predict this showcase's stub performance, end-to-end RAG/API latency, cold-start time, or another GPU's speed. They also do not evaluate later LoRA-scale or prompt changes. No new inference or GPU deployment was performed for this summary.

## Separate prompt/context sweep

Numeric evaluation summary from the Qwen 3.5 9B (vLLM BF16, A100-40GB, `enable_thinking=false`) prompt & context-projection sweep. Raw model outputs, private catalog inputs, and full prompt wires are excluded from this showcase.

## Highlights (`comparison_metrics.json`)

- **Sweep runs**: 10 prompt variants × 10 synthetic multi-turn cases = **100 outputs**
- **Format compliance**: **100 / 100** (0 length truncations)
- **Automated hard guardrail pass**: **94 / 100** (10/10 on `r02_v02`, `r02_v05`, `r02_v09`, `r02_v10`)
- **Server latency (p50 / p95)**: `2.06s – 2.86s` / `3.07s – 3.84s` (HTTP client p50: `2.49s – 3.38s`)
- **Paired comparison (20 manually reviewed outputs)**: `10/10` format & guardrail pass on both `paired_literature_only` and `paired_draft_kb_comparison`
