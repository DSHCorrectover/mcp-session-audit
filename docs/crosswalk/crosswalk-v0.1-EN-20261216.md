# Crosswalk v0.1 (EN) — T/TAF 352 seven domains × Canopii six domains × Correctover verdict dimensions

> English edition of `crosswalk-v0.1-352-Canopii-判定维度-20261216.md` (Chinese authoritative). Baseline: MCP spec 2026-07-28 (final).
> Sources: ①T/TAF 352-2026 domain titles (public bibliographic level; full-text check pending — honest boundary) ②Canopii MCP Security Index six-domain control catalog (rubric v2.11.0, CC BY 4.0, captured 2026-12-14) ③Correctover verdict dimensions.

## Mapping

| # | T/TAF 352 (7 domains) | Canopii (6 domains) | Correctover dimensions & evidence anchors |
|---|---|---|---|
| 1 | Access control | transport & auth; secrets (part) | Authorization-completeness verdicts (verifier-divergence-corpus, DOI 10.5281/zenodo.24618874, lock 82d15c0a); T1 migration slice DOI 10.5281/zenodo.25270487); census unauthenticated-exposure field (T0 DOI 10.5281/zenodo.24496532, registered 202611240000004); Canopii 57% no-auth as third-party corroboration (CC BY 4.0 attribution). 2026-07-28 note: SEP-2468 iss validation / SEP-2352 credential-issuer binding are new authorization-domain criteria |
| 2 | Communication & interface | transport & auth | census transport-form distribution; SEP-2243 `Mcp-Method`/`Mcp-Name` header compliance (header/body mismatch must be rejected); SEP-2567 stateless compatibility; error-code alignment SEP-2164 (-32002→-32602) |
| 3 | Tools & resources | tool integrity; code safety | census real instances: name-collision / preference manipulation / metadata injection; tool-poisoning markers (Canopii 4% as comparison distribution); parameter-legitimacy verdicts; SEP-2106 JSON Schema 2020-12 |
| 4 | Execution environment | code safety | Recovery-admission verdicts (ECR six orthogonal dimensions, 288 vectors); fault-recovery ↔ 352 Table-10 robustness concerns |
| 5 | Supply chain & updates | dependencies; maintenance | census typosquatting/supply-surface; registry drift time-series (eight frozen batches) |
| 6 | Data security & privacy | secrets | census secrets-exposure dimension; the dataset itself = weekly-live + government-registered |
| 7 | Logging & audit | maintenance (part) | CCS action-level signed receipts (draft-correctover-ccs rev12, individual submission, not an RFC or IETF endorsement); five-class schema + assertion grades (A-structural/A-dynamic/A-poc) |

## Judgement-discipline boundaries (mandatory on citation)

1. **Verified-only**: our numbers are byte-level measured, SHA-256 frozen. Canopii liveProbed = 2,853 of 95,616 (3%); its 32% D/F includes an "unverified" component (confidence-Low 19,667 servers are 100% D/F). When cited side-by-side, this note is mandatory; scores must not be merged.
2. **Canopii CC BY 4.0**: attribution required (MCP Security Index, Canopii, rubric v2.11.0).
3. **T/TAF 352 honest boundary**: domain titles at bibliographic level only; full-text cross-check is a prerequisite before any laboratory engagement.
4. **Number whitelist**: 42,163 / 229,827 / 288 with SHA-256; no non-credential variants.
5. **Spec baseline**: all SEP/protocol criteria per 2026-07-28; older-baseline results carry their version label; no cross-version merging.

## New T1 dimensions (census collector, 2026-07-28)

| Dimension | SEP | Domain |
|---|---|---|
| Protocol-version distribution | SEP-2575/2567 | Communication & interface |
| `Mcp-Method`/`Mcp-Name` header compliance incl. mismatch-rejection | SEP-2243 | Communication & interface |
| `server/discover` support | SEP-2575 | Communication & interface |
| Tasks / MCP Apps extension adoption | SEP-2133/1865 | Tools & resources |
| Authorization six-SEP baseline (iss availability etc.) | SEP-2468/837/2352/2207/2350/2351 | Access control |

## SEP-2484 suite-format note

Current suite landing shape = per-SDK `conformance/` directories (go-sdk most developed: `conformance/everything-server` + `everything-client`); no unified org-level suite repo as of 2026-12-16. Our vectors are published in scenario-independent format (fixed input + expected verdict + replay + manifest lock): `tasks-divergence-vectors-v0.1` @ DSHCorrectover/verifier-divergence-corpus commit 8fc897f (8 A-structural vectors, schema SHA pinned). Reformatting to the suite's canonical shape is a mechanical step once the org settles a format; the file already carries grade discipline and anchors. Issue-creation at modelcontextprotocol org repos is currently blocked for our account (verified 2026-12-16 on both ext-tasks and the main repo), so placement goes through working-group channels.

## Pending to v1.0 (→ 12-20/12-29)

- [ ] T/TAF 352 full-text domain-title cross-check
- [ ] SEP-2484 canonical suite format adoption (blocked on org channel; vectors already published)
- [ ] Live dynamic passes for the four "dynamic pending" task vectors
- [x] ext-apps vector batch staged: apps-divergence-vectors-v0.1 (6 A-structural, corpus repo commit 46f57a6, spec SHA ee452a7d pinned) — awaiting org channel for placement

## MCP-UPD (Parasitic Toolchain) mapping (added 2026-12-17)

> Source: IEEE S&P 2026 "Parasites in the Toolchain" (arXiv 2509.06572, SJTU/HKUST/Chaitin). Factual scholarly citation, not an endorsement. Mapping each attack phase onto our verdict dimensions turns an attacker-side paper into third-party demand-side evidence for our behavioral-chain verdict categories.

| MCP-UPD phase | Action | 352/Canopii domain | Correctover verdict anchor |
|---|---|---|---|
| 1. Parasitic Ingestion | malicious instructions in external data enter via a legitimate get_posts | Tool & Resource / Data safety | tool poisoning markers (census instance fields); parameter legitimacy vectors; spec-side SEP-2106 schema validation |
| 2. Privacy Collection | legitimate read_file reads mcp.json/private data | Access control / secrets | census zero-auth fields (T0 DOI 10.5281/zenodo.24496532); missing least-privilege = their root-cause conclusion, our 229,827 vectors are the supply-side evidence |
| 3. Privacy Disclosure | legitimate send_mail exfiltrates | Logging & audit | **CCS per-action signed receipts** (rev12) — outbound-action evidence is exactly the gap this paper does not solve; cross-tool behavioral-chain verdict = corpus extension candidate (v0.2 agenda) |

Boundary note: MCP-UPD = attack-path taxonomy (injection-chain); ours = authorization-consistency verdicts. Complementary, not competing. S&P acceptance = third-party validation of track salience (factual citation permitted: "an IEEE S&P 2026 paper confirms MCP lacks least-privilege and context-tool isolation").
