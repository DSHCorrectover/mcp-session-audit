#!/usr/bin/env python3
"""Reproduce the MCP Security Index 2026-12 headline-vs-data audit.
Usage: reproduce.py [--offline]  (offline = use frozen snapshot directly)
Tries live publisher data first; falls back to frozen snapshot (SHA-256 in snapshot-SHA256.txt)."""
import json, hashlib, urllib.request, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "snapshot-data.json")
URL = "https://index.canopii.dev/mcp-security-index/2026-12/data.json"

def load():
    if "--offline" in sys.argv:
        raw = open(SNAP, "rb").read()
        return json.loads(raw), f"SNAPSHOT sha256={hashlib.sha256(raw).hexdigest()}"
    try:
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (correctover-audit/1.0)"})
        raw = urllib.request.urlopen(req, timeout=60).read()
        print(f"live data fetched: {len(raw)} bytes")
        return json.loads(raw), "LIVE"
    except Exception as e:
        print(f"live fetch failed ({e}); using frozen snapshot")
        raw = open(SNAP, "rb").read()
        return json.loads(raw), f"SNAPSHOT sha256={hashlib.sha256(raw).hexdigest()}"

d, src = load()
g = {x['grade']: x['n'] for x in d['grades']}
fails = sum(c['fail'] for c in d['controls'])
low = d['confidence'][2]['servers']
df = g['D'] + g['F']
ctrl = {c['id']: c for c in d['controls']}
checks = [
    ("D+F total", df, 23777),
    ("control fail instances (upper bound)", fails, 9014),
    ("low-confidence pool", low, 19667),
    ("D grade", g['D'], 19625),
    ("unexplained D/F (>=)", df - fails, 14763),
    ("dynamic.reachable evaluated", ctrl['dynamic.reachable']['evaluated'], 0),
    ("dynamic.auth_enforced evaluated", ctrl['dynamic.auth_enforced']['evaluated'], 0),
    ("gov.signed_releases evaluated", ctrl['gov.signed_releases']['evaluated'], 0),
]
ok = True
print(f"data source: {src}")
for name, got, exp in checks:
    s = "PASS" if got == exp else "FAIL"
    if got != exp: ok = False
    print(f"{s}  {name}: got={got} expected={exp}")
print("\nOVERALL:", "ALL PASS — audit findings reproduce" if ok else "MISMATCH — publisher may have revised data; re-audit required")
sys.exit(0 if ok else 1)
