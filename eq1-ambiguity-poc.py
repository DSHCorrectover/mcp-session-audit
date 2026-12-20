#!/usr/bin/env python3
"""Eq.1 (arXiv 2608.09867 Appendix A) concatenation-ambiguity toy PoC.
Faithful transcription of the proposed hash chain; shows cross-session
binding collision under variable-length identifiers, fixed by PAE encoding.
Public-safe: no vendor system touched. A-structural evidence."""
import hashlib, json, sys

H = lambda b: hashlib.sha256(b).hexdigest()

def chain_eq1(userid, session, prev_reasoning, salt1="s1", salt2="s2"):
    return H(userid.encode() + session.encode()
             + H(prev_reasoning.encode() + salt2.encode()).encode()
             + salt1.encode())

def _seg(tag, b): return tag + b":" + str(len(b)).encode() + b":" + b

def chain_pae(userid, session, prev_reasoning, salt1="s1", salt2="s2"):
    inner = H(_seg(b"tau", prev_reasoning.encode()) + _seg(b"salt2", salt2.encode()))
    return H(_seg(b"user", userid.encode()) + _seg(b"sess", session.encode())
             + _seg(b"prev", inner.encode()) + _seg(b"salt1", salt1.encode()))

pairs = [("user1", "sessionA", "block-0"), ("user", "1sessionA", "block-0")]
h1, h2 = chain_eq1(*pairs[0]), chain_eq1(*pairs[1])
p1, p2 = chain_pae(*pairs[0]), chain_pae(*pairs[1])
out = {"eq1_ambiguous": h1 == h2, "eq1_pair1": h1, "eq1_pair2": h2,
       "pae_distinct": p1 != p2}
print(json.dumps(out, indent=1))
assert out["eq1_ambiguous"], "expected ambiguity collision"
assert out["pae_distinct"], "PAE fix must separate the pairs"
print("PASS: Eq.1 collides on variable-length ids; PAE encoding fixes it.",
      file=sys.stderr)
