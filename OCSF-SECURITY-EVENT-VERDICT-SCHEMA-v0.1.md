# OCSF security-event verdict & reconciliation schema v0.1 (pinned, 2026-12-26)

> Origin: community refinement in BerriAI/litellm#60995 (feature thread, Dec 2026). This document pins the wording committed in-thread by DSHCorrectover: "the disposition and reconciliation namespaces stay separate, since they answer different questions — what was decided versus what the ledger saw."
> Companion: draft-correctover-ccs-12 (individual submission, not an RFC or IETF endorsement); Verdict Authority Profile v0.1.

## 1. Two namespaces, two questions

**Disposition (what was decided at enforcement time):** exactly three states.

| State | Meaning |
|---|---|
| `allow` | request admitted; decision inputs digest recorded |
| `refuse` | request denied pre-execution; rule fired |
| `undecidable` | no determinate verdict; treated as refuse by default (fail closed) |

**Reconciliation (what the ledger observed post-call):** two signals plus bookkeeping.

| Field | Meaning |
|---|---|
| `reconciliation_mismatch` | downstream layer reports a block after a side effect already happened |
| `post_hoc_block` | **subtype of** `reconciliation_mismatch`: enforcement layer reported BLOCK while execution-layer observation shows the call ran |
| `matched` / `pending` | bookkeeping states, never verdicts |

Flat enum = `3+2` (disposition ∪ reconciliation signals, bookkeeping excluded); nested = `3+1` (reconciliation as a nested object under disposition). Implementers may choose either; **the two namespaces must never merge**, because they answer different questions.

## 2. Verdict object (minimal, digest-convention compatible)

```json
{
  "verdict": {
    "decision": "allow | refuse | undecidable",
    "rule_id": "string, stable identifier of the rule that fired",
    "decision_inputs_digest": "sha256 over JCS-canonicalized, rule-pinned input fields",
    "event_id": "uuidv7, correlated to the request lifecycle"
  },
  "reconciliation": {
    "status": "matched | reconciliation_mismatch | post_hoc_block | pending",
    "checked_at_ms": "epoch ms of the ledger check",
    "side_effect_ref": "idempotency key or downstream call id; nullable only before first observation"
  }
}
```

Canonicalization: **JCS (RFC 8785) over rule-pinned fields only** — the rule declares which inputs are decision-relevant; everything else is excluded from the digest. This avoids both digest drift and unnecessary PII/content leakage in SIEM-visible payloads.

## 3. Async guard (attribution: community, nexalyticsai in litellm#60995)

When the ledger check happens asynchronously after a timeout, `side_effect_ref` and `checked_at_ms` **must still be populated** (with the observation that triggered the late check), so downstream SIEM joins do not silently drop delayed reconciliations. A `pending` reconciliation that never resolves must surface as `undecidable`-adjacent in review, never as an implicit allow.

## 4. Open cross-check

`ESCALATE (committed: False)` behavior — whether an escalated decision that was not committed produces a disposition row, a reconciliation row, or both — is an open vector. A minimal test fixture mirroring the four replay vectors has been offered by a community implementer (attribution: nexalyticsai, litellm#60995); fixture credit belongs to the implementer. This document pins the schema; vectors land in [ccs-conformance-vectors](https://github.com/DSHCorrectover/ccs-conformance-vectors) once the fixture cross-check round completes.
