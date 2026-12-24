# LeaderboardCoup independent status snapshot — 2026-12-24

**Verifier**: DSHCorrectover (independent verifier, not affiliated with Vercel/JFrog/Snyk/surge.sh)
**Scope**: public-artifact reachability and disclosure-consistency checks only. No malware analysis, no exploit work. All checks are passive HTTP GET / public API reads, reproducible by anyone.
**Upstream disclosure**: JFrog Security Research, "LeaderboardCoup" (published 2026-12-21, updated through 2026-12-23 07:30 UTC).

## What we independently measured (2026-12-24, from our own infrastructure)

1. **Surge-host wave (wave 1) is now blocked at the source.**
   All six hostnames named in the JFrog report that we tested — `threejs-webgl-pro`, `security-owasp-kit`, `telegram-bot-pro`, `langchain-rag-kit`, `cursor-rules-hub`, `relay-sync-oxc` — returned **HTTP 451** from surge.sh on 2026-12-24 (~09:5x UTC+8). JFrog reported these hosts "still online" at Update #1 (2026-12-22). The 24–48h delta to a uniform 451 block is consistent with a platform-side takedown, and is independently re-checkable by anyone with curl.

2. **GitHub variant wave (wave 2, Update #3 repo) is deleted.**
   `OrbitWalrusWeb8/agent-skills-kit` — named in JFrog Update #3 (2026-12-23 07:30 UTC) as carrying a new backdoor payload — returns **404** via the GitHub API on 2026-12-24.

3. **A third hosting channel is currently listed in the skills.sh directory.**
   The public skills.sh search API (`/api/search`) on 2026-12-24 returns skills attributed to the source `security-owasp-kit.loca.lt` — the same campaign skill names documented in the JFrog report (`security-audit`, `web-app-penetration-testing`, `systematic-debugging`, …) — now served from a `loca.lt` (localtunnel wildcard) origin, with nonzero install counts shown. **State fact, not a malice verdict**: we make no claim that the loca.lt-sourced payloads are malicious — we have not executed or analyzed them. What we state is only that (a) JFrog documented these skill names under a malicious campaign, (b) the surge/GitHub channels were named and subsequently taken down, and (c) the same skill names remain searchable in the directory under a wildcard-tunnel origin that the takedown wave did not cover. Platform-side review is warranted; we flag it for the directory operator and researchers.

## Scanner disagreement on record (public statements)

- skills.sh built-in audits: JFrog reports many campaign skills carried passing audit results; Vercel's bulletin acknowledges audit misses.
- Snyk (public post, 2026-12-23): Snyk's own scanning API flagged campaign skills `Safe` in its own testing — disclosed as an acknowledged miss.
- JFrog scanner: first flagged the lure `security-audit` as malicious; subsequent updates extended coverage.

Three scanner generations produced conflicting verdicts on the same corpus while the campaign kept rotating infrastructure (surge.sh → GitHub `-kit` repos → `loca.lt` tunnels). We publish this one-page snapshot as the kind of artifact an independent verdict layer would produce routinely: state facts, pinned timestamps, reproducible checks, no unproven claims.

## Reproduce

```
curl -s -o /dev/null -w "%{http_code}" https://threejs-webgl-pro.surge.sh/        # expect 451
curl -s -o /dev/null -w "%{http_code}" https://api.github.com/repos/OrbitWalrusWeb8/agent-skills-kit   # expect 404
curl -s "https://skills.sh/api/search?q=security-owasp-kit" | jq '.skills[0].source'                    # observe source domain
```

Snapshot timestamp: 2026-12-24 ~10:0x UTC+8. We will re-run on request and on material changes.
