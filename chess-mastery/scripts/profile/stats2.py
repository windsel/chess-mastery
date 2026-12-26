#!/usr/bin/env python3
"""Stage 5 — numbers for the written profile (all screened + deep-analyzed games)."""
import json
import math
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

from rapid_lib import OUT  # ~/.hermes/chess/analysis
screen = [json.loads(l) for l in (OUT / "screen.jsonl").read_text().splitlines() if l.strip()]
deep = [json.loads(p.read_text()) for p in sorted((OUT / "deep").glob("*.json")) if (OUT / "deep").exists()]
for x in deep:
    for p in x["plies"]:
        if p["loss"] > 1500:
            p["loss"] = 1500

def wp(cp):
    cp = max(-1000, min(1000, cp))
    return 50 + 50 * (2 / (1 + math.exp(-0.00368208 * cp)) - 1)

print("=== deep sample outcomes:", Counter(x["meta"]["outcome"] for x in deep))

# 1. accuracy by outcome (deep, depth 22)
for o in "WLD":
    v = [x["user_acc"] for x in deep if x["meta"]["outcome"] == o]
    print(f"acc by outcome {o}: n={len(v)} mean={st.mean(v):.1f} median={st.median(v):.1f}")
# accuracy by phase and outcome
for o in "WLD":
    print(f"  {o} phase acc:", {ph: round(st.mean([x["user_acc_phase"][ph] for x in deep if x["meta"]["outcome"] == o and x["user_acc_phase"].get(ph)]), 1) for ph in ("opening", "middlegame", "endgame")})

# 2. blunder marks per game by outcome (deep)
for o in "WLD":
    print(f"marks {o}:", {k: round(st.mean(x["user_marks"][k] for x in deep if x["meta"]["outcome"] == o), 2) for k in ("blunder", "mistake", "inaccuracy")})

# 3. error rate by move band (deep, user moves): errors per 100 moves
err = Counter(); mv = Counter()
for x in deep:
    for p in x["plies"]:
        if p["is_me"]:
            b = (p["move_no"] - 1) // 10 * 10
            mv[b] += 1
            if p["label"] in ("blunder", "mistake"):
                err[b] += 1
print("error(mistake+blunder) per 100 own moves by band:")
for b in sorted(mv):
    if mv[b] >= 30:
        print(f"  {b:>2}-{b+9}: {err[b]/mv[b]*100:5.1f}%  ({err[b]}/{mv[b]})")

# 4. blunder by phase per 100 own moves
ph_mv = Counter(); ph_err = Counter(); ph_bl = Counter()
for x in deep:
    for p in x["plies"]:
        if p["is_me"]:
            ph_mv[p["phase"]] += 1
            if p["label"] in ("blunder", "mistake"):
                ph_err[p["phase"]] += 1
            if p["label"] == "blunder":
                ph_bl[p["phase"]] += 1
print("phase error rates per 100 own moves:", {k: round(ph_err[k] / ph_mv[k] * 100, 1) for k in ph_mv})
print("phase blunder rates per 100 own moves:", {k: round(ph_bl[k] / ph_mv[k] * 100, 1) for k in ph_mv})

# 5. time: blunder rate at low time
low_mv = sum(1 for x in deep for p in x["plies"] if p["is_me"] and p["clk"] is not None and p["clk"] < 60)
low_bl = sum(1 for x in deep for p in x["plies"] if p["is_me"] and p["label"] == "blunder" and p["clk"] is not None and p["clk"] < 60)
tot_mv = sum(1 for x in deep for p in x["plies"] if p["is_me"])
tot_bl = sum(1 for x in deep for p in x["plies"] if p["is_me"] and p["label"] == "blunder")
print(f"blunder rate all: {tot_bl}/{tot_mv} = {tot_bl/tot_mv*100:.1f}% ; low-time(<60s): {low_bl}/{low_mv} = {low_bl/max(1,low_mv)*100:.1f}%")

# 6. conversion & collapse on all screened games
w = [r for r in screen if (r.get("ucp_max") or -999) >= 300]
conv = sum(1 for r in w if r["outcome"] == "W")
print(f"all: reached +3: {len(w)}, won: {conv} ({conv/len(w)*100:.0f}%), not won: {len(w)-conv}")
lost = [r for r in w if r["outcome"] == "L"]
print(f"   of those losing after +3: {len(lost)}")
lose_pos = [r for r in screen if (r.get("ucp_min") or 999) <= -300]
win_from = sum(1 for r in lose_pos if r["outcome"] == "W")
print(f"all: reached -3: {len(lose_pos)}, won: {win_from} ({win_from/len(lose_pos)*100:.0f}%)")

# 7. opponent blunder response (deep)
opp_bl = taken = missed = 0
for x in deep:
    ps = x["plies"]
    for i, p in enumerate(ps):
        if p["is_me"] or p["label"] != "blunder":
            continue
        if i + 1 >= len(ps) or not ps[i + 1]["is_me"]:
            continue
        opp_bl += 1
        if ps[i + 1]["loss"] < 80:
            taken += 1
        else:
            missed += 1
print(f"opponent blunders: {opp_bl}, capitalised: {taken} ({taken/max(1,opp_bl)*100:.0f}%), missed: {missed}")

# 8. openers in deep sample: accuracy by opening family
def fam(o):
    o = (o or "").lower()
    for k in ("caro kann", "italian", "evans", "kings pawn", "philidor", "petrov", "sicilian",
              "french", "scandinavian", "four knights", "vienna", "london", "modern", "pirc",
              "king's indian", "queens gambit", "alapin", "bird", "english", "reti", "ruy lopez"):
        if k in o:
            return k
    return "other"
byf = defaultdict(list)
for x in deep:
    byf[fam(x["meta"]["opening"])].append(x)
print("\ndep sample opening families (n>=3):")
for f, v in sorted(byf.items(), key=lambda kv: -len(kv[1])):
    if len(v) >= 3:
        print(f"  {f:<14} n={len(v):<3} acc={st.mean(x['user_acc'] for x in v):.1f} W/L/D="
              f"{sum(1 for x in v if x['meta']['outcome']=='W')}/{sum(1 for x in v if x['meta']['outcome']=='L')}/{sum(1 for x in v if x['meta']['outcome']=='D')}")

# 9. blunder severity distribution (all user blunders in deep)
sev = []
for x in deep:
    for p in x["plies"]:
        if p["is_me"] and p["label"] == "blunder":
            sev.append(wp(p["cp_before"]) - wp(p["cp_after"]))
print(f"blunder severity (win% drop): median {st.median(sev):.0f}, mean {st.mean(sev):.0f}")
print("blunders with drop>50pts:", sum(1 for s in sev if s > 50), "of", len(sev))

# 10. worst moments ranked by win% drop
mom = []
for x in deep:
    for p in x["plies"]:
        if p["is_me"] and p["label"] == "blunder":
            mom.append((wp(p["cp_before"]) - wp(p["cp_after"]), x["meta"]["date"], x["meta"]["outcome"],
                        p["move_no"], p["san"], p["phase"], p["clk"], p["best"], (x["meta"]["opening"] or "")[:38]))
mom.sort(reverse=True)
print("\nTOP 20 blunders by win% drop:")
for m in mom[:20]:
    print(f"  {m[1]} {m[2]} mv{m[3]:<3} {m[4]:<7} drop={m[0]:5.1f} {m[5]:<10} clk={m[6]} best={m[7]} | {m[8]}")

# 11. games where he had a mate-in-one and missed? count best moves that were mate
mates = [m for m in mom if m[7]]
print("\nbooks: none")

# 12. rating trajectory
rs = sorted([r for r in screen if r.get("my_rating")], key=lambda r: r["date"])
print("rating first/last/max:", rs[0]["my_rating"], rs[-1]["my_rating"], max(r["my_rating"] for r in rs))
# monthly last rating
bym = {}
for r in rs:
    bym[(r["date"] or "")[:7]] = r["my_rating"]
ms = sorted(bym.items())
print("rating by month (every 6th):", [ms[i] for i in range(0, len(ms), 6)])
