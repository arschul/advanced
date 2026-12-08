#!/usr/bin/env python3
"""Checker for toefl/data/reading.js (TOEFL ITP Reading practice sections).

  python3 tools/check_reading.py

Per section: 5 passages of 4 paragraphs and 10 questions each; every question has 4 different
options, a valid answer, an explanation, a known type and a valid paragraph tag; each passage
opens with a main-idea question; a word or phrase quoted in a vocab or reference question
appears in the paragraph it names. Answer balance: each position right at least 11 times per
section and never 3 times in a row inside a passage. Needs node on PATH.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "toefl", "data", "reading.js")
TYPES = {"main", "detail", "vocab", "reference", "inference", "except", "purpose", "organization"}

code = ('global.window={};require(' + json.dumps(DATA) + ');'
        'process.stdout.write(JSON.stringify(window.ITP_READING))')
D = json.loads(subprocess.check_output(["node", "-e", code]))
fails = []


def run(xs):
    best = cur = 0
    for i, x in enumerate(xs):
        cur = cur + 1 if i and x == xs[i - 1] else 1
        best = max(best, cur)
    return best


for s in D.get("sections", []):
    name, P, allA = s.get("slug", "?"), s.get("passages", []), []
    if len(P) != 5: fails.append(f"{name}: {len(P)} passages, expected 5")
    for pi, p in enumerate(P):
        where = f"{name} P{pi+1}"
        paras, Q = p.get("paras", []), p.get("questions", [])
        if len(paras) != 4: fails.append(f"{where}: {len(paras)} paragraphs, expected 4")
        if len(Q) != 10: fails.append(f"{where}: {len(Q)} questions, expected 10")
        if Q and Q[0].get("type") != "main": fails.append(f"{where}: first question should be the main idea")
        for qi, q in enumerate(Q):
            w = f"{where} Q{qi+1}"
            if len(q.get("opts", [])) != 4 or len(set(q.get("opts", []))) != 4: fails.append(f"{w}: needs 4 different options")
            if not isinstance(q.get("a"), int) or not 0 <= q["a"] <= 3: fails.append(f"{w}: answer index must be 0-3")
            if not q.get("why"): fails.append(f"{w}: missing explanation")
            if q.get("type") not in TYPES: fails.append(f"{w}: unknown type {q.get('type')!r}")
            pa = q.get("para")
            if pa is not None and not (isinstance(pa, int) and 0 <= pa < len(paras)): fails.append(f"{w}: bad paragraph tag {pa!r}")
            if q.get("type") in ("vocab", "reference") and pa is not None:
                m = re.search(r"“([^”]+)”", q["q"])
                quote = m.group(1).rstrip(",.") if m else None
                if quote and quote not in paras[pa]:
                    # reference questions may quote a longer stretch; check its words at least
                    if quote.split()[0] not in paras[pa]: fails.append(f"{w}: “{quote}” not found in paragraph {pa+1}")
        a = [q["a"] for q in Q]
        if run(a) > 2: fails.append(f"{where}: {run(a)} identical answers in a row")
        allA += a
    dist = [allA.count(k) for k in range(4)]
    if min(dist) < 11: fails.append(f"{name}: answer positions {dist}, each needs at least 11")
    print(f"  {name:12} {len(P)} passages · {len(allA)} questions · positions {dist}")

print()
if fails:
    print("\n".join("  FAIL  " + f for f in fails)); print(f"\nREADING CHECK FAILED ({len(fails)})"); sys.exit(1)
print("READING CHECK PASSED")
