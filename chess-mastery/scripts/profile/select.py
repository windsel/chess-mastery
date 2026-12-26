#!/usr/bin/env python3
"""Stage 1b — choose the 100 most instructive rapid games out of the screened pool."""
import json
import random
import sys
from pathlib import Path

from rapid_lib import OUT  # ~/.hermes/chess/analysis
recs = [json.loads(l) for l in (OUT / "screen.jsonl").read_text().splitlines() if l.strip()]
print("screened:", len(recs))

chosen = {}
reasons = {}


def add(r, why):
    if r["uuid"] in chosen:
        return False
    chosen[r["uuid"]] = r
    reasons[r["uuid"]] = why
    return True


def n(r, k):
    return (r.get("user_marks") or {}).get(k, 0)


# 1. collapses: had a winning eval (+3 or more) and did not win
coll = [r for r in recs if r["outcome"] != "W" and (r.get("ucp_max") or -99999) >= 300]
coll.sort(key=lambda r: -(r.get("ucp_max") or 0))
for r in coll[:16]:
    add(r, "collapse_from_winning")

# 2. comebacks: was lost (-3 or worse) and drew or won
come = [r for r in recs if r["outcome"] in ("W", "D") and (r.get("ucp_min") or 99999) <= -300]
come.sort(key=lambda r: (r.get("ucp_min") or 0))
for r in come[:16]:
    add(r, "comeback_from_lost")

# 3. blunder-heavy games (worst user accuracy)
bl = sorted(recs, key=lambda r: (n(r, "blunder") * 3 + n(r, "mistake")))
for r in reversed(bl[-14:]):
    if add(r, "blunder_heavy"):
        pass

# 4. longest games (endgame learning)
for r in sorted(recs, key=lambda r: -(r.get("n_plies") or 0))[:14]:
    add(r, "long_endgame")

# 5. shortest losses (opening disasters / early blunders)
short = sorted([r for r in recs if r["outcome"] == "L"], key=lambda r: r.get("n_plies") or 0)
for r in short[:12]:
    add(r, "short_loss")

# 6. time-related games (flag / timeout)
tm = [r for r in recs if "time" in (r.get("termination") or "").lower()]
tm.sort(key=lambda r: r.get("n_plies") or 0)
for r in tm[:12]:
    add(r, "time_scramble")

# 7. clean wins (models)
cw = sorted([r for r in recs if r["outcome"] == "W"], key=lambda r: -(r.get("user_acc") or 0))
for r in cw[:12]:
    add(r, "clean_win")

# 8. draws
for r in sorted([r for r in recs if r["outcome"] == "D"], key=lambda r: -(r.get("n_plies") or 0))[:6]:
    add(r, "draw")

# 9. wins against higher-rated opponents
gk = sorted([r for r in recs if r["outcome"] == "W" and (r.get("opp_rating") or 0) - (r.get("my_rating") or 0) >= 50],
            key=lambda r: -((r.get("opp_rating") or 0) - (r.get("my_rating") or 0)))
for r in gk[:6]:
    add(r, "win_vs_higher_rated")

print("after rules:", len(chosen))

# 10. opening coverage — for the most common opening families, make sure one game is in
from collections import Counter, defaultdict
def fam(r):
    o = (r.get("opening") or "").lower()
    for k in ("caro kann", "italian", "evans", "kings pawn", "philidor", "petrov", "sicilian",
              "french", "scandinavian", "four knights", "vienna", "london", "modern", "pirc",
              "king's indian", "queens gambit", "alapin", "bird", "english", "reti"):
        if k in o:
            return k
    return "other"
fams = Counter(fam(r) for r in recs)
have = Counter(fam(r) for r in chosen.values())
for f, c in fams.most_common(12):
    if have.get(f, 0) == 0:
        cand = [r for r in recs if fam(r) == f]
        # pick a mid-length loss/win, median accuracy
        cand.sort(key=lambda r: abs((r.get("n_plies") or 0) - 70))
        for r in cand:
            if add(r, f"opening_cover:{f}"):
                break

# 11. fill to 100 with a date-stratified deterministic sample of the rest
random.seed(20261226)
rest = [r for r in recs if r["uuid"] not in chosen]
rest.sort(key=lambda r: (r.get("date") or "", r.get("uuid") or ""))
while len(chosen) < 100 and rest:
    idx = len(chosen) * len(rest) // max(1, (100 - len(chosen)) + 1)
    r = rest.pop(min(idx, len(rest) - 1))
    add(r, "fill_stratified")
for r in rest:
    if len(chosen) >= 100:
        break
    add(r, "fill")

sel = list(chosen.keys())[:100]
(OUT / "selected.json").write_text(json.dumps(sel, indent=1))
(OUT / "selected_reasons.json").write_text(json.dumps(reasons, indent=1))
print("selected:", len(sel))
print(Counter(reasons[u] for u in sel).most_common())
import collections
c = collections.Counter(r["outcome"] for r in chosen.values())
print("outcomes:", dict(c), "white share:", sum(1 for r in chosen.values() if r["me_white"]))
print("years:", sorted(Counter((r.get("date") or "")[:4] for r in chosen.values()).items()))
print("time controls:", Counter(r.get("time_control") for r in chosen.values()).most_common())
