# Position: What Is Actually Irreplaceable Here


> **演进注（2026-12-16）**：本文写作时的协议基线为 2025-06-18/2025-11-25。规范 2026-07-28 已移除 `Mcp-Session-Id` 与握手（SEP-2567/2575）——本文 Session-as-Identity 论点的历史记录原样保留；v2 对位升级见 [STATELESS-IDENTITY.md](STATELESS-IDENTITY.md)（自报 `_meta` 零验证 + explicit-handle 零授权绑定 + 官方原文承认无会话下无法安全 scoping）。
*Correctover (Guigui Wang). Individual submission, not an RFC or IETF endorsement.*

The technical layer is fully reproducible by design: vectors are public, formats are imitable, signature mechanics are industry table stakes. What cannot be reproduced is the accumulated third-party record around them.

## Three layers that cannot be forged

1. **Third-party precedent chain**: CrewAI maintainers validated our vectors, fixed upstream, and credited publicly; Justin Kintzele aligned his recovery-admission mapping to our receipt fields; Ahmed Mribai records conformance results in our evidence-row format; AeP Labs builds its audit framing on our ASSERTION-GRADES; PHM-Audit registers self-assessments as A-poc candidates against our corpus. A competitor would have to make every citing party rewrite history.
2. **Structural neutrality**: a platform vendor cannot audit itself. Whoever sells the evidence layer gets asked "who checks the checker" first.
3. **Verifier track record**: each officially-confirmed fix can only be earned case by case.

## Boundary of reproducibility

- **Vector corpus**: bytes are copyable; the production system is not. The early-ecosystem snapshot cannot be re-taken (servers have since patched and closed). Discovery priority is timestamped and third-party confirmed (small-order Ed25519 forgery, Session-Id subject-binding gap, App-tool guard short-circuit).
- **Decision engine**: code is forkable (MIT); the calibration is not. Every design decision traces to a real adversarial exchange (six-state disposition from a live-worker objection; anchor-refresh workflow from a drift catch; assertion grades from a retracted over-claim). A reimplementation starts at version N of ours, with none of the case history.

## Consequence

A second engine can be built; a second court cannot. The price the audited party pays tracks the precedent history, not the code.

Anchors cited are public artifacts only: google/adk-python #6099 (comments 7314685346 / 7314785509 / 7314970998), ahmedmribai/agents-kit #3, crewAIInc/crewAI #5888, DSHCorrectover/verifier-divergence-corpus (HEAD 5a6731390a48), DSHCorrectover/edge-verifier-matrix-20261128 profile v0.3 (commit 0f6c9a5).

Guigui Wang | Correctover
