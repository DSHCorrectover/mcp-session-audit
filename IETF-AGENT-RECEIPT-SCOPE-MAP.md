# IETF Agent-Receipt Landscape: One-Page Scope Map (v1.0, 2026-12-18)

> Maintained by Correctover (Guigui Wang). Purpose: the agent-receipt space now has four active-or-recent IETF lines with overlapping vocabulary but different scopes. This page separates them so implementers stop confusing authorization with evidence, evidence with compliance, and records with verdicts. Statuses checked against datatracker 2026-12-18.

## The four lines

| Draft | Scope (one sentence) | Layer | Status (2026-12-18) | Signature basis |
|---|---|---|---|---|
| `draft-liu-agent-operation-authorization-02` | Structured authorization: proposal JWT → AS → AOA token, OPA/Rego enforcement at RS, agent-to-agent delegation chain | Authorization issuance (pre-hoc) | **Expired 2026-09-17** (rev02, 24pp) — still cited as normative base by alibaba/open-agent-auth | OAuth/OIDC stack, JWT |
| `draft-farley-acta-signed-receipts-04` | Base receipt format for access-control decisions on agent tool calls (type `protectmcp:decision`), with evidence predicates, commitment mode (RFC 6962 selective disclosure), test vectors | Receipt format (base) | Active (rev04, 49pp, expires 2027-05-26) | Ed25519 + RFC 8785 JCS |
| `draft-marques-asqav-compliance-receipts-09` | Compliance profile over the ACTA lineage: tightens OPTIONAL→REQUIRED, ML-DSA-65 mandatory, two-anchor timestamping, EU AI Act Art.12/26/50 + DORA Art.17 + 7 US regime bindings, Audit Pack | Regulatory evidence profile | Active (rev09, 140pp, expires 2027-03-25) | ML-DSA-65 (FIPS 204) via AKP JWK |
| `draft-correctover-ccs-12` | Verdict records: signed receipts covering the *verdict* layer (policy binding, key anchoring, spent-state, negative-control vectors), backed by an independent corpus of 229,827 replayable tool-level conformance vectors | Verdict semantics + data | Active (rev12; individual submission, not an RFC or IETF endorsement) | Ed25519, out-of-band key anchoring |

## The seams nobody owns alone

1. **Authorization ≠ verdict.** liu proves an action was authorized; nothing in liu, acta, or marques proves the decision was *correct* against an independent baseline. marques states this itself (§6: an issuer signature "does not establish the truth of every statement").
2. **Evidence predicates need verdict authorities.** acta-04 §4 `evidence.source` already carries third-party signed claims (`authority` + `kid` + `alg` + `sig`). A corpus-backed verdict authority — an independent party publishing replayable verdict baselines — is the natural occupant of that field. No draft defines how such an authority is authorized, keyed, or audited. That is the open slot.
3. **Compliance ≠ correctness.** marques binds receipts to record-keeping obligations (retention, timestamps, audit packs) across 10 regimes, but retention proves you *kept* the record, not that the recorded decisions were *right*.

## What Correctover occupies

The verdict-data layer: an independent, government-registered, weekly-updated corpus (42,163 MCP servers census + 229,827 tool-level vectors, DOI-published, SHA-256 frozen, third-party replayable) plus verifier implementations (npm `ccs-verifier@1.8.1`, PyPI `1.8.2`) and negative-control vectors (`key-anchoring-v0.1`). Cross-draft work: crosswalk tables and conformance rows are published as each ecosystem adopts them (crewAI #5888, x402 replay ledger, paymnts/APAF-1).

## Pointer rules for implementers (the one-liner version)

- Want to authorize agent actions before they run? → liu (check its expiry) / agentauth WG.
- Want a base receipt format for tool-call decisions? → acta-04 (Ed25519, MCP-native).
- Need regulatory evidence under EU AI Act / DORA / SEC 17a-4 / HIPAA? → marques-asqav-09 (ML-DSA-65, Audit Pack).
- Need to prove the *decisions themselves* were correct against an independent, replayable baseline? → correctover-ccs verdict layer + corpus. Nobody else ships the data.

---
*Corrections welcome via issues. All statuses datatracker-verified 2026-12-18. This page is documentation of the landscape, not a claim of IETF status for any draft.*
