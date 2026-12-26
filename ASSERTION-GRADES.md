# Conformance-Grade Assertions — 断言等级与复算预注册规范 v1.0

_Absorbed 2026-11-29 from the AER-1/x402/qwen-code working rounds. This codifies
the evidence disciplines this repository's verdicts already follow, so they
hold for every future consumer of the registry, radar, and census outputs._

## 1. Assertion grades (mandatory on every published verdict)

| Grade | Meaning | Allowed language | Forbidden |
|---|---|---|---|
| **A-structural** | Source-anchored observation only; line refs verified against the artifact at a pinned commit | "the X branch does not call Y", "the contract is comment-only" | Attack-narrative framing ("two executions", "bypass chain executes") |
| **A-dynamic** | Reproduced locally against the real artifact; script or test committed alongside | Grade A-structural language + "reproduced with <script>, counts: …" | Claims about other parties' live deployments |
| **A-poc** | End-to-end two-party repro committed, re-runnable by third parties, posted where the vendor can consume it | Grade A-dynamic language + severity reasoning | Severity claims beyond what the repro demonstrates |

**Rule**: a verdict may not carry an attack narrative above its grade. The
#18667 incident (QwenLM/qwen-code, 2026-11-29): every line reference was true;
the claimed path was unreachable because the App catch branch never routes to
the replay handler. Published without a grade. Cost: public retraction, P0→P3.
Had this table existed, the framing would have been blocked at publication.

## 2. digest_value + digest_scope (any published hash must state both)

A hash without scope is a checksum with a footnote. Every pinned hash in this
repo's outputs must state:

- **digest_value** — the hash itself
- **digest_scope** — what exactly it covers (a file at commit X? JCS bytes
  minus member? a tool-list version at grant time?)

Rationale from the verifier-divergence corpus rounds: two parties recomputing
"different bytes, same name" is the failure mode this rule kills.

## 3. Pre-registered recomputation (open verdicts invite re-derivation)

When this repo publishes a verdict against a third-party artifact, the verdict
carries a standing commitment: an independent party may re-run the fixed
replay and post the counts publicly — either way. Precedents: x402 #4510
intake, AER-1 corpus replay (143/146), qwen-code #17854 fix-acceptance
pre-registration.

## 4. Caller-graph gate (before any reachability claim)

"Handler X exists" is not "path P reaches handler X". Before publishing any
claim that code routes to a handler: enumerate **all** callers of the handler,
trace each enclosing catch/if branch, and confirm every reachable path matches
the claim. Gate tool (Correctover workspace): `tools/callgraph-gate.py` —
run it; if it lists a caller whose branch goes elsewhere, the claim is
falsified until every branch is traced.

## Test discriminative power (M13, 2026-12-26)

Assertion grades cover the *claims*; M13 covers the *tests that verify them*. Any
test/spec/fixture delivered as part of a disclosure or conformance run must carry
discriminative-power evidence:

- **Mutation check**: reversing the assertion must make the test fail. A test that
  cannot fail (catch-all handlers, terminal `assert.ok(true)`) is a green light
  without a sensor — invalid as evidence.
- **Direct behavior pin**: where possible, assert the *observed* output of the
  implementation under test (captured from a real run), not a tautology.

Case record: PR#867 (x402-doctor vectors) CV5 originally passed on every path
(`assert.fail` swallowed by its own `catch`); fixed in `a19373d` with a
mutation-verified assertion after the host reviewer flagged it.
