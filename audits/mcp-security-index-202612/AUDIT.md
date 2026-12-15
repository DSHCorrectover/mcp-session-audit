# Audit: MCP Security Index 2026-12 headline vs its own published data

**Auditor**: Guigui Wang, Correctover
**Date**: 2026-12-15
**Subject**: Canopii MCP Security Index, December 2026 edition (capturedAt 2026-12-14T07:49:42.755Z, scoringVersion 2.11.0)
**Source data**: publisher's own CC BY 4.0 release — `https://index.canopii.dev/mcp-security-index/2026-12/data.json`
**Nature**: good-faith methodology audit from publisher's own numbers. No scraping beyond the publisher's own public data files. All numbers below are computed from that file; reproduction script included.

## TL;DR

The December 2026 headline — **"32% of MCP servers score D or F"** — is, by the index's own data, **dominated by servers that were not verified, not by servers that failed verification**. The methodology page states "Absence of evidence is not safety." The headline contradicts that principle, because the majority of the D/F population cannot be explained by any failed control.

## Finding 1 (structural): D-grade is ~100% a confidence-ceiling artifact

From `data.json`:

- Grade D: **19,625** servers; Grade F: **4,152**; D+F = **23,777** (headline "32%")
- Confidence tier "Low (under 40% verified)": **19,667** servers, avgScore 40, dfPct 100
- Sum of all 32 control `fail` counts: **9,014** (fail *instances*, an upper bound on failing servers, since one server can fail multiple controls)

The D grade band is 40–59. A server scoring exactly 40 is a confidence-ceiling score. The Low-confidence pool (19,667) accounts for **~100% of the D population** (19,625). Even granting every control failure to a distinct server, **at most 37.9% of the D+F population has any failed control**; **≥14,763 servers (62.1%) carry a D or F that no control failure explains** — they are "unverified", rendered as "unsafe".

## Finding 2: dynamic controls were evaluated 0 times

The marketing page states "We reached 2,856 live MCP endpoints." In the same edition's scoring data, the two dynamic controls evaluated **zero** servers:

- `dynamic.reachable`: evaluated = **0**
- `dynamic.auth_enforced`: evaluated = **0**

Live probing is the index's differentiating claim, yet it contributes nothing to the December scores. Static source/metadata review is the actual basis of all 75,193 scored servers.

## Finding 3: a catalog entry that never ran

`gov.signed_releases` (weight 2): evaluated = **0**, notChecked = **75,193**. The control is listed in the fixed catalog but has never executed for the scored population.

## Finding 4: the "57% no authentication" framing mixes "no auth" with "not evaluated"

`auth.declared`: fail = **0**, pass = 4,568, evaluated = 47,669, failPct = 0%. The 57% headline counts servers where the control could not establish declared auth — i.e. mostly the same unverified/low-confidence population — as "declare no authentication". Verified and unverified populations are conflated in a single headline number.

## What we are NOT saying

- We are not claiming the scoring rubric is unfair in design. The rubric (deterministic scoring, flaw caps, confidence caps) is internally coherent and the methodology is honest about caps — *for a score*.
- The problem is the **headline narrative**: a marketing-grade "32% insecure" claim whose majority population is "we couldn't verify", published alongside a methodology that explicitly disclaims exactly this inference.
- We make no claim about Canopii's intent. This is a data-vs-narrative consistency audit.

## Why this matters to the field

Buyers, journalists and regulators read "31% of MCP servers score D or F" as "31% verified insecure". The verification-grade population (High ≥80% verified: 46,411 servers, dfPct 8) tells a much more defensible story: **8% D/F among well-verified servers** — which is still a serious number, and one the field can act on without conflating epistemic states.

## Reproduction (≈10 min, no credentials)

```bash
curl -sL https://index.canopii.dev/mcp-security-index/2026-12/data.json -o d.json
python3 - <<'PY'
import json
d=json.load(open('d.json'))
g={x['grade']:x['n'] for x in d['grades']}
fails=sum(c['fail'] for c in d['controls'])
low=d['confidence'][2]['servers']
df=g['D']+g['F']
print("D+F:", df, "| control fails (upper bound, instances):", fails,
      "| low-confidence pool:", low,
      "| unexplained D+F >=:", df-fails)
print("dynamic evaluated:", {c['id']:c['evaluated'] for c in d['controls'] if c['id'].startswith('dynamic.')})
print("signed_releases evaluated:", [c['evaluated'] for c in d['controls'] if c['id']=='gov.signed_releases'][0])
PY
```

Expected output: `D+F: 23777 | control fails: 9014 | low pool: 19667 | unexplained >= 14763` and `dynamic evaluated: 0`.

## Contact

Guigui Wang | Correctover — wangguigui@correctover.com
Our own MCP census work (42,163 servers, byte-level measured, government-registered data asset, SHA-256 frozen baseline) is published independently; we audit published aggregate claims as part of building verifiable agent-security baselines.

*This audit uses only the publisher's own CC BY 4.0 data files. If the December data file is revised, we will re-run and correct publicly.*
