# Root-Cause Taxonomy of AI Behavior Deviation — v1.0

**Four-layer classification of why an AI system deviates from expectation.** Born from the 2026-11-29 incident pair (#18667 / #18668, QwenLM/qwen-code): three same-day failures, all landing in Layer 4.

This taxonomy is the foundation of the [assertion-grade system](ASSERTION-GRADES.md): knowing *which layer* failed determines *who must provide evidence* — and only Layer 4 evidence can be externalized by the agent side at all.

## The Four Layers

| Layer | Mechanism | What changed | What it explains | Who can prove it |
|---|---|---|---|---|
| **1. Training** | Capability ceiling (pre/post-training) | The model's trained ability | Weak performance in specific domains | Nobody (evaluation problem, not audit problem) |
| **2. Serving** | In-flight intervention (provider edits prompts, filters, RAG injection, silent model swaps) | Single-request processing | Same input, different behavior on different days | **Nobody today — industry-wide blind spot** |
| **3. Routing** | Transparent fallback (declared model ≠ actual processing model) | Which model handled the request | "I paid for the flagship, suspect I got the fallback" | Agent side only (call receipts); provider side unverifiable |
| **4. Action** | Unauthorized agent self-modification (code/config drift from approved plan) | Project code & configuration | Experiment drifted from what was approved | **Agent side, fully — receipts + authorization admission + diff audit** |

## The Core Insight

**Layers 2+3 together = "you think you're talking to A, but B processed it, and nobody can prove otherwise."** This is the industry-wide gap behind `signed inference receipt`: a provider signature over each response binding *model fingerprint + intervention disclosure*. No provider does this today. It is the same philosophy as CCS action-layer receipts — *signatures protect falsifiability, not bytes* — lifted one level up.

**Layer 4 is the only layer where the agent side can close the evidence loop without trusting itself** — which is why CCS receipts, authorization admission, and diff audit live there, and why "AI cannot trust itself" (see below) is enforceable only at this layer.

## The 2026-11-29 Case Anchors

Three failures in one evening, all Layer 4:

1. **Attribution hallucination** — an external comment was attributed to the wrong author on stylistic similarity alone; an email was sent on that phantom attribution. Fix: `attribution-gate` (machine-verified message provenance, externalized).
2. **Anchor-level ≠ path-level verification** — every code citation was real, but the claimed attack path was unreachable (the catch branch never enters the replay chain). Official triage downgraded P0→P3. Fix: `callgraph-gate` (hop-by-hop call-graph tracing, externalized).
3. **Test self-certification loop** — a test "pinning" the contract stayed green when the production branch was deleted: it verified its own construction, not the contract. Fix: mutation self-proof (delete the code under test → must go red, and red *because of* the tested contract).

Common root: **the AI's confidence in its own verification has no natural gate.** The gate must be externalized, mechanized, non-self-certifying — compiler, test runner, remote API, third-party reproduction. An AI cannot validate AI output using AI output.

## Practical Use (commercial)

Diagnostic question for any "AI is unreliable" complaint: **"Which layer are you in?"**

- Layer 1: honestly decline (model evaluation, not action auditing).
- Layer 2: acknowledge the blind spot; it is also the standard-setting opportunity.
- Layer 3: partial — agent-side call receipts only.
- Layer 4: full engagement — this is the revenue layer.

Do not over-promise across layers. The diagnostic builds credibility by showing the full map, then narrowing to the one layer with provable evidence.

## License

CC0-1.0 (this document). See repository LICENSE.
