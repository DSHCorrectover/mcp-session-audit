# Vendor doc evidence: Anthropic managed-MCP control-plane bypass admission (claude-artifacts, 2026-12-17)

> Individual submission artifacts by Correctover. No IETF endorsement implied. Quoted vendor text is verbatim, unmodified. Read-only observation of a public documentation page; no vendor contact, no disclosure process involved (this is the vendor's own published text, not a vulnerability report).

## What happened

Between 2026-12-16 and 2026-12-17 (UTC snapshot dates), Anthropic added a new caveat paragraph to its public page [`code.claude.com/docs/en/managed-mcp`](https://code.claude.com/docs/en/managed-mcp) (Claude Code managed MCP connectors, allowlist section). We capture daily SHA-256-pinned snapshots of this page as part of our notary self-audit pipeline, so the change is byte-evidenced on both sides.

## Verbatim added text (+9 visible-text lines, 0 deletions)

> On v2.1.337 or later, the claude-artifacts server that Claude uses to publish artifacts also loads without an allowlist entry. If you add that server to the denylist, Claude might still publish with the built-in Artifact tool. To stop Claude from publishing artifacts, turn them off for your organization.

## Three admissions in one paragraph

1. **Allowlist bypass**: a built-in server (`claude-artifacts`) loads *without* an allowlist entry (v2.1.337+).
2. **Denylist insufficiency**: denylisting that server does not stop publishing — the built-in Artifact tool still publishes.
3. **The real control lives outside the MCP allowlist/denylist plane**: full suppression requires a separate org-level toggle, not the managed-MCP control surface.

This is the third vendor-documented instance in our evidence set that the managed-MCP allowlist/denylist plane is not a complete security boundary (prior instances: mods bypassing the control plane, 2026-11-17; the standing disclaimer that Anthropic "doesn't security-audit or manage any MCP server", still verbatim in place as of 2026-12-19).

## Evidence chain (third-party re-verifiable)

| Link | Evidence | How to re-verify |
|---|---|---|
| Before | snapshot 2026-12-16, raw sha256 `48ea62d322c1…`, text sha256 `a51988e5…` | paragraph absent |
| After | snapshot 2026-12-17, raw sha256 `24c57c7dc8ed…`, text sha256 `5bcd1064…` | paragraph present; still present 2026-12-18 (`6088f82c…`) |
| Diff | +9 visible-text lines / −0, all in the quoted paragraph; remaining ~57 KB delta is Mintlify build noise (visible-text caliber immune) | extract visible text, diff |
| Integrity | Ed25519 (RFC 8032) receipts over daily manifests | verify with any RFC 8032 implementation; signer fingerprint `sha256:34b64b122ae754d371760b3fd18ddff2` |
| Live page | current `code.claude.com/docs/en/managed-mcp` | search "claude-artifacts" |

Snapshots and receipts are retained in the private notary archive (`fusion/notary-snapshots/2026-12-16`, `…/2026-12-17`, `…/2026-12-18`); hash excerpts above are sufficient for third-party corroboration against the live page, which still contains the paragraph.

## Reading discipline (our own guardrail)

The paragraph documents **one built-in bypass for artifact publishing only**. It does not say "the MCP security model is broken", and we do not extend it beyond its own text. We cite vendor prose verbatim and let the three sentences above speak.

## Scope note

The page also still carries the standing disclaimer (verbatim): "…, but doesn't security-audit or manage any MCP server." Vendor disclaimer + vendor-documented bypass are read together: the control plane is explicitly not a security boundary *by the vendor's own documentation*.

---
Signed-off-by: Guigui Wang <wangguigui@correctover.com> (Correctover)
