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

## 7. ML-DSA-65 implementation check (2026-12-18, measured; upgraded to spec-anchored)

**Spec anchor (authoritative): NIST FIPS 204, Table 2** (DOI 10.6028/NIST.FIPS.204; full-text PDF SHA-256 `57239b9f84c03227...` prefix, 3,291,746 bytes, archived locally 2026-12-18). ML-DSA-65: Category 3, pk **1952 B** / sk **4032 B** / sig **3309 B**. marques-09 §5.1 byte counts are consistent with — and now superseded by — the FIPS 204 anchor.

Two independent implementations, differential run (divergence matrix v0.1, `case/pqc-mldsa/`):

| check | @noble/post-quantum 0.8.0 | dilithium-py 1.5.1 |
|---|---|---|
| baseline verify | ACCEPT, sizes match FIPS Table 2 | ACCEPT, sizes match |
| pk length ±1 (§3.6.2 shall) | exception (RangeError, explicit length gate) | exception (ValueError, explicit length gate) |
| sig length ±1 (§3.6.2 shall) | **exception** (RangeError) | **silent REJECT** (returns False) — **rejection-behavior divergence** |
| tampered sig (mid bitflip) | REJECT | REJECT |

**Recorded divergences** (implementation-level, not pass/fail): (1) sig-length violation surfaces as exception on noble vs boolean False on dilithium-py — integrators wrapping verify() must normalize both forms before mapping to a verdict; (2) argument orders are opposite on both call sites (`sign(msg, sk)`/`verify(sig, msg, pk)` on noble vs `sign(sk, msg)`/`verify(pk, msg, sig)` on dilithium-py) — mis-ordered calls surface as length errors, not argument errors; (3) dilithium-py exposes no HashML-DSA surface (VG-3 variant-ambiguity vector: implementation-surface absent). Verdict records under this profile **shall** carry an `error_class` field (exception/type vs return-false) for ML-DSA verdicts.
