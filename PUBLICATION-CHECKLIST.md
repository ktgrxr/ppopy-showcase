# Showcase publication and incident checklist

This is a manual release procedure, not an installed background monitor.

1. Keep `ling123/ppopy-qwen35-9b-qlora-runs` private. Check the authenticated repository setting and, separately, unauthenticated access to the repository, README and a known dataset/review file. Hugging Face may return **401**, rather than the previously requested 404, for an inaccessible private repository. A non-200 response alone does not establish privacy; verify `private=true` with the owner account as well. Previously downloaded copies cannot be revoked by changing repository visibility.
2. Keep `examples/turn.json` consistent with the existing synthetic API contract. Do not copy the private catalog or real product inputs to fix a schema example.
3. Preserve the `/mirror/` static mount before the root demo mount. The mirror consumes output APIs; do not restore the excluded operational app.
4. Publish aggregate final evaluation numbers only. No raw model answers, prompts, dataset/review rows, product records or reference-document excerpts. State evaluator/runtime limitations alongside metrics.
5. Complete the Hugging Face privacy check before the publication decision. Do not infer approval from automated tests or change the main branch directly.
6. Share the exact task-branch diff/PR with Doyeong before merging further public changes. The repository owner/developer decides the merge and visibility. The current clone was already public when this review began.
7. If private KB rules, actual AFA policy, app operational content, product data, reference-document text, credentials or personal information are discovered after publication, an authorized owner must immediately set the GitHub repository private, then remove the material and review history/artifacts before considering republication. Do not merely delete the latest file while leaving exposed history. Revoke exposed credentials if any. Do not claim continuous monitoring without an actual watcher.

## Local checks (no GPU or external inference)

From the repository root:

```powershell
uv run --project courses/ai-applications/experiments/cos-agent python -m pytest -q courses/ai-applications/experiments/cos-agent/tests/test_agent.py tests/test_showcase_entrypoints.py
node --test smart-mirror/model.test.mjs
git diff --check
```

This checkout intentionally lacks the original source manifest, private runtime, and original acceptance fixtures. Do not claim original-project acceptance or clinical correctness from showcase tests.
