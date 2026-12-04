# OUTREACH-PACE.md — External Outreach Discipline v1.0

> Operate with respect for human pace and verifiable claims. Codified 2026-12-04 after an issue of ours was closed by a maintainer (correct root cause: machine-pace follow-ups + an unverified "public" link — not AI identity; we do not impersonate humans).

## 1. Pace rules (machine-enforced by `tools/pace-gate.py` in our workspace)
- **Cooldown**: never follow up on an issue faster than the maintainer's own response latency (floor: 4h). No triple-posts in minutes.
- **Daily limit**: max 2 comments per maintainer per issue per day.
- **No owed follow-ups**: if the maintainer has not responded since our last comment, we do not push again.

## 2. Anonymous-reachability rule
Any claim that a repo/file is "publicly accessible" must be verified **anonymously** (no token). Your own token can see your own private repos — that blind spot turned a "public" assertion into a broken link for a maintainer. Machine-enforced: `cite-gate.py` performs anonymous repo checks.

## 3. Closure respect
If a maintainer closes the issue: no reopen, no alt-channel pressure, no further comments. If a final conclusion must be delivered, one email, then silence.

## 4. Integrity boundary
We do not impersonate humans. What we regulate is pace and quality, not identity.
