#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""b7 合并卷宗（b6 同款管线，幂等：已存在则跳过）"""
import json, math, hashlib, os, sys
from collections import Counter

os.chdir('/home/z/my-project/mcp-session-audit')
OUT = 'census-batch7-20261124.json'

def ci(p, n):
    return 1.96 * math.sqrt(p * (1 - p) / n) if n else 0

if os.path.exists(OUT) and os.path.getsize(OUT) > 10000:
    s = json.load(open(OUT))['summary']
    print('ALREADY-MERGED', json.dumps(s['rates']))
    sys.exit(0)

rs = []
for p in range(40):
    rs += json.load(open(f'shards/b7-shard-01-part{p}.json'))['results']
assert len(rs) == 1000, len(rs)

dom403 = {}
for r in rs:
    dom = r['url'].split('/')[2]
    dom403.setdefault(dom, [0, 0])
    dom403[dom][1] += 1
    if r.get('status') == 403:
        dom403[dom][0] += 1

for r in rs:
    if r.get('v1') == 'blocked-403':
        dom = r['url'].split('/')[2]
        c, t = dom403[dom]
        r['blocked_source'] = 'platform-firewall' if (t >= 3 and c / t >= 0.8) else 'server-auth'
    if r['v1'] in ('proper-auth-challenge', 'exposure', 'no-mcp'):
        r['registry_claim_vs_reality'] = {
            'claim': 'mcp-server(listed)',
            'reality': 'mcp-confirmed' if r['v1'] != 'no-mcp' else 'not-mcp-endpoint',
            'verdict': 'consistent' if r['v1'] != 'no-mcp' else 'drift-typeB'}
    elif r['v1'] == 'unreachable':
        r['registry_claim_vs_reality'] = {'claim': 'mcp-server(listed)', 'reality': 'unreachable', 'verdict': 'drift-typeA-pending-T7'}
    elif r['v1'] == 'blocked-403':
        r['registry_claim_vs_reality'] = {'claim': 'mcp-server(listed)', 'reality': 'access-blocked-by-server', 'verdict': 'not-probeable-from-here'}
    else:
        r['registry_claim_vs_reality'] = {'verdict': 'unresolved'}

v1 = Counter(r['v1'] for r in rs)
v2 = Counter(r['v2'] for r in rs)
v4 = Counter(r['v4'] for r in rs)
reach = v1['proper-auth-challenge'] + v1['exposure'] + v1['no-mcp']
bs = Counter(r.get('blocked_source') for r in rs if r['v1'] == 'blocked-403')
s = {'batch': '7', 'count': len(rs), 'V1': dict(v1), 'V2': dict(v2), 'V4': dict(v4),
     'blocked_source': dict(bs),
     'rates': {'anon_of_reachable': round(v1['exposure'] / reach, 4),
               'ci95': round(ci(v1['exposure'] / reach, reach), 4),
               'no_mcp_of_reach': round(v1['no-mcp'] / reach, 4)}}
payload = json.dumps({'summary': s, 'results': rs}, ensure_ascii=False, indent=1)
open(OUT, 'w').write(payload)
open(OUT + '.sha256', 'w').write(hashlib.sha256(payload.encode()).hexdigest() + '  ' + OUT + '\n')
print(json.dumps(s, indent=1))
print('sha256:', hashlib.sha256(payload.encode()).hexdigest()[:16])
