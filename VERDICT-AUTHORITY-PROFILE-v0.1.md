# Verdict Authority Profile v0.1 (draft, 2026-12-18)

> Author: Guigui Wang (Correctover). Companion proposal to draft-farley-acta-signed-receipts-04 §4 `evidence.source` and to draft-correctover-ccs-12 (individual submission, not an RFC or IETF endorsement). Defines how a third-party verdict authority — an independent party publishing replayable decision baselines — is authorized, keyed, and audited when cited inside an agent action receipt. First-mover text; open for co-authoring (VeritasActa/drafts#10).

## 1. Definition

A **verdict authority** is an independent party that:

1. maintains a **pinned, versioned baseline** (a signed rulebook and/or a corpus of replayable decision vectors, SHA-256 frozen),
2. issues **verdict claims** of the form "receipt bytes R, replayed against baseline B@vN, produce decision D",
3. publishes the method and evidence so that **anyone holding R and B@vN can re-derive D** without contacting the authority.

It does NOT attest "the decision is correct" in the abstract; it attests a replayable, falsifiable statement.

## 2. Authority authorization (three tiers)

| Tier | Meaning | Evidence a verifier checks |
|---|---|---|
| VERIFIED | Authority's own key is anchored **out of band** — verifier obtained the public key through a channel the authority does not control (published crosswalk row, registry entry, signed conformance ledger) | key fingerprint match against out-of-band record; `anchor_match: true` |
| ACCEPTED | Key pinned from a prior verified exchange; downgrade requires re-verification | pinned-key continuity |
| UNPINNED | No out-of-band record; claim evaluates but MUST read `PASS-UNPINNED`, never a bare pass | absence of anchor |

Negative control: a forged claim that is internally consistent (valid signature under a *different*, attacker-published key) MUST read `PASS-UNPINNED` under this profile — never `PASS`. (Basis: key-anchoring-v0.1 vectors, DSHCorrectover/ccs-conformance-vectors @ ef7ee48.)

## 3. Verdict claim shape (mandatory)

```json
{
  "claim_type": "verdict:replay",
  "receipt_ref": "sha256:<receipt bytes>",
  "baseline": { "id": "<corpus-or-rulebook id>", "version": "vN", "digest": "sha256:..." },
  "decision": "allow | deny | hold",
  "decision_reason": "<vocabulary-bound reason>",
  "method": { "verifier": "<name+version>", "profile_revision": "<rev>" }
}
```

Requirements: `baseline.digest` MUST be resolvable offline (Audit Pack-style, cf. marques-09 §10); `decision_reason` MUST draw from a declared vocabulary; the claim is signed by the authority's pinned key; single-use/nonce semantics for replay-freshness follow draft-correctover-ccs-12 §1.9 spent-state.

## 4. Divergence handling (normative ask for receipt formats)

When a receipt's own decision and an authority verdict claim disagree, or two authorities disagree:

1. Verifiers MUST report **both** claims verbatim (never pick silently);
2. receipts SHOULD carry both signatures — divergence itself is evidence;
3. freshness: a claim replayed against a baseline version older than the receipt's `policy_digest` generation MUST be marked `stale`, not `failed`.

## 5. Open items

- Registry model for tier-VERIFIED anchoring (who runs it, governance) — candidate: the crosswalk/conformance ledger pattern already in use (crewAI #5888, x402 replay ledger, paymnts/APAF-1 rows).
- ML-DSA-65 support parity (marques-09 makes it mandatory) — verifier work in progress.
- Interaction with acta-04 §6 commitment mode (selective disclosure of evidence fields).

## 6. Provenance

- Landscape map: `IETF-AGENT-RECEIPT-SCOPE-MAP.md` (this repo).
- Proposal thread: VeritasActa/drafts#10, jagmarques/asqav-sdk#785.
- Live precedent for the authority role: Correctover corpus (DOI-published, government-registered 202611240000004, weekly-updated).

## 7. ML-DSA-65 implementation check (2026-12-18, measured)

`@noble/post-quantum` submodule `ml-dsa.js`, `ml_dsa65`, Node 24: keygen → pk **1952 B** / sk 4032 B; sign(msg, sk) → sig **3309 B**; verify(**sig, msg, pk**) → `true`; tampered-message and foreign-key cases both rejected. Byte sizes match marques-09 §5.1 exactly (1952/3309 per FIPS 204) — cross-profile verification with the Asqav lineage is feasible with this library. Note the non-standard argument order (`sig, msg, pk`), unusual vs Ed25519 conventions; wrap it.
