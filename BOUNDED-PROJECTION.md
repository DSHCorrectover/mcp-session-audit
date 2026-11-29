# Bounded Projection for Verdicts — 判定投影规范 v1.0

_Absorbed 2026-11-29 from QwenLM/qwen-code's classifier projection design
(`mcp-classifier-input.ts`, the most mature implementation we have audited).
This is now a requirement on every verdict/dossier this repo publishes that
feeds downstream LLMs, humans, or other verifiers._

## Rules (from the Qwen L5 teacheable pattern)

1. **Budgeted projection.** Every projected payload carries hard budgets:
   total chars, per-string chars, nesting depth, entries per container.
   A single hostile input must not overflow the consumer's window or burn
   its timeout. (Qwen: 16,000 total / 2,000 per string / depth 8 / 64 entries.)

2. **Visible truncation.** Every cut leaves an in-place marker
   (`…[truncated N chars]`, `[omitted: …]`) and sets top-level flags.
   **Omitted content is never presented as absent.** Silent truncation of
   safety-relevant context is a verdict defect.

3. **Self-reported metadata is forwarded only as marked-untrusted.** Hints
   (readOnlyHint, idempotentHint, …) travel with an explicit unverified
   label reaching the consumer's instructions.

4. **Forwarder×prompt coupling test (bidirectional).** Any key the forwarder
   emits must be named by the consumer's instructions, and the test asserts
   both directions. A key added to the forwarder without a matching
   instruction mention fails CI. (This repo's verifier prompts and
   findings-registry row schemas are subject to the same rule.)

5. **Hostile-name hygiene.** Upstream names are only validated as strings;
   cap the raw name, strip control characters, and project the raw form —
   not the normalized one that may hide drift.

## Status of our consumers

- findings-registry rows: budgeted (row caps in LISTINGS.md) ✓, visible
  truncation for long evidence strings — enforced from this spec forward.
- verifier prompts: annotation keys forwarded are named in the prompt
  (coupling test to be added to qc/ CI).

## Provenance

Reverse-ammo origin: our strike-group M7 mode checks other agents' forwarders
for this coupling. First target set: gemini-cli, opencode (live-fire round 2).
