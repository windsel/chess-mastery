#!/usr/bin/env python3
"""Stage 4 — readable moments: turning points, worst blunders, time-pressure facts."""
import json
from collections import Counter
from pathlib import Path

from rapid_lib import OUT  # ~/.hermes/chess/analysis
deep = [json.loads(p.read_text()) for p in sorted((OUT / "deep").glob("*.json"))]
for _x in deep:
    for _p in _x["plies"]:
        if _p.get("loss",0) > 1500:
            _p["loss"] = 1500  # clamp mate-driven losses

rows = []
turn_rows = []
for x in deep:
    ucp = x["ucp"]
    meta = x["meta"]
    # worst user moment
    worst = max((p for p in x["plies"] if p["is_me"] and p["label"]), key=lambda p: p["loss"], default=None)
    if worst:
        rows.append(dict(date=meta["date"], outcome=meta["outcome"], opening=(meta["opening"] or "")[:40],
                         my=meta["my_rating"], opp=meta["opp_rating"], n=x["n_plies"],
                         move=worst["move_no"], side="W" if worst["mover_white"] == meta["me_white"] else "B",
                         san=worst["san"], loss=worst["loss"], phase=worst["phase"], clk=worst["clk"],
                         best=worst["best"], alts=worst.get("multipv"), acc=x["user_acc"],
                         uuid=x["uuid"]))
    # biggest swing away from a winning position: first move after which ucp drops below 0 when it was >= 200 before
    prev = ucp[0]
    for i, p in enumerate(x["plies"]):
        cur = ucp[i + 1]
        if p["is_me"] and prev >= 200 and cur <= 0:
            turn_rows.append(dict(date=meta["date"], outcome=meta["outcome"], opening=(meta["opening"] or "")[:40],
                                  move=p["move_no"], san=p["san"], loss=p["loss"], phase=p["phase"], clk=p["clk"],
                                  best=p["best"], before=prev, after=cur, uuid=x["uuid"]))
            break
        prev = cur

rows.sort(key=lambda r: -r["loss"])
print(f"games analysed: {len(deep)}")
print("\nWORST USER MOMENTS (top 25):")
for r in rows[:25]:
    alts = "; ".join(f'{a["move"]}({a["cp"]/100:+.1f})' for a in (r["alts"] or [])[:3]) if r["alts"] else ""
    print(f'{r["date"]} {r["outcome"]} mv{r["move"]:<3} {r["san"]:<7} -{r["loss"]/100:<5.2f} {r["phase"]:<10} '
          f'clk={r["clk"]} best={r["best"]} [{alts}] {r["opening"]}')
print(f"\nTURNAROUNDS from +2 to <=0: {len(turn_rows)}")
for t in sorted(turn_rows, key=lambda t: -t["loss"])[:20]:
    print(f'  {t["date"]} {t["outcome"]} mv{t["move"]:<3} {t["san"]:<7} -{t["loss"]/100:.2f} {t["phase"]:<10} '
          f'clk={t["clk"]} {t["before"]/100:+.1f}->{t["after"]/100:+.1f} best={t["best"]} ({t["opening"]})')

# time pressure facts
bl_me = [p for x in deep for p in x["plies"] if p["is_me"] and p["label"] == "blunder"]
low = [p for p in bl_me if p["clk"] is not None and p["clk"] < 60]
verylow = [p for p in bl_me if p["clk"] is not None and p["clk"] < 20]
print(f"\nblunders (user): {len(bl_me)}, with <60s left: {len(low)} ({len(low)/max(1,len(bl_me))*100:.0f}%), <20s: {len(verylow)}")
allmoves = [p for x in deep for p in x["plies"] if p["is_me"]]
print(f"all user moves: {len(allmoves)}, <60s share {sum(1 for p in allmoves if p['clk'] is not None and p['clk']<60)/max(1,len(allmoves))*100:.0f}%")
