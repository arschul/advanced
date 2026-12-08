#!/usr/bin/env python3
"""Checker for toefl/data/listening.js (TOEFL ITP Listening practice sections).

  python3 tools/check_listening.py

Per section: Part A has 30 items, Part B 2 conversations x 4 questions, Part C 3 talks x 4
questions; every question has 4 options, a valid answer index and an explanation; speakers
are M or W. Answer balance: in Part A each position is right at least 6 times and never
3 times in a row; across Parts B and C together each position is right at least 4 times.
Needs node on PATH.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "toefl", "data", "listening.js")

code = ('global.window={};require(' + json.dumps(DATA) + ');'
        'process.stdout.write(JSON.stringify(window.ITP_LISTENING))')
L = json.loads(subprocess.check_output(["node", "-e", code]))
fails = []


def q_ok(where, q):
    if len(q.get("opts", [])) != 4:
        fails.append(f"{where}: needs 4 options")
    if not isinstance(q.get("a"), int) or not 0 <= q["a"] <= 3:
        fails.append(f"{where}: answer index must be 0-3")
    if not q.get("why"):
        fails.append(f"{where}: missing explanation")
    if len(set(q.get("opts", []))) != len(q.get("opts", [])):
        fails.append(f"{where}: duplicate options")


def longest_run(xs):
    best = cur = 0
    for i, x in enumerate(xs):
        cur = cur + 1 if i and x == xs[i - 1] else 1
        best = max(best, cur)
    return best


for s in L.get("sections", []):
    name = s.get("slug", "?")
    A, B, C = s.get("a", []), s.get("b", []), s.get("c", [])
    if len(A) != 30: fails.append(f"{name}: Part A has {len(A)} items, expected 30")
    if len(B) != 2: fails.append(f"{name}: Part B has {len(B)} conversations, expected 2")
    if len(C) != 3: fails.append(f"{name}: Part C has {len(C)} talks, expected 3")
    for i, it in enumerate(A):
        q_ok(f"{name} A{i+1}", it)
        if not it.get("conv") or any(sp not in ("M", "W") for sp, _ in it["conv"]):
            fails.append(f"{name} A{i+1}: conversation speakers must be M or W")
    for i, cv in enumerate(B):
        if len(cv.get("questions", [])) != 4: fails.append(f"{name} B{i+1}: expected 4 questions")
        if any(sp not in ("M", "W") for sp, _ in cv.get("conv", [])): fails.append(f"{name} B{i+1}: speakers must be M or W")
        for j, q in enumerate(cv.get("questions", [])): q_ok(f"{name} B{i+1}.{j+1}", q)
    for i, t in enumerate(C):
        if len(t.get("questions", [])) != 4: fails.append(f"{name} C{i+1}: expected 4 questions")
        if t.get("speaker") not in ("M", "W"): fails.append(f"{name} C{i+1}: speaker must be M or W")
        for j, q in enumerate(t.get("questions", [])): q_ok(f"{name} C{i+1}.{j+1}", q)
    a = [it["a"] for it in A]
    bc = [q["a"] for cv in B for q in cv["questions"]] + [q["a"] for t in C for q in t["questions"]]
    da, dbc = [a.count(k) for k in range(4)], [bc.count(k) for k in range(4)]
    if min(da) < 6: fails.append(f"{name}: Part A answer positions {da}, each needs at least 6")
    if longest_run(a) > 2: fails.append(f"{name}: Part A has {longest_run(a)} identical answers in a row")
    if min(dbc) < 4: fails.append(f"{name}: Parts B+C answer positions {dbc}, each needs at least 4")
    print(f"  {name:12} A {da} run={longest_run(a)} · B+C {dbc} · {len(A)+sum(len(x['questions']) for x in B+C)} questions")

print()
if fails:
    print("\n".join("  FAIL  " + f for f in fails))
    print(f"\nLISTENING CHECK FAILED ({len(fails)})")
    sys.exit(1)
print("LISTENING CHECK PASSED")
