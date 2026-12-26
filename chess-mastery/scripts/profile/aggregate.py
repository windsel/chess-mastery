#!/usr/bin/env python3
"""Stage 3 — aggregate the screen (all rapid games) + deep results (100 chosen) into a report."""
import json
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

from rapid_lib import OUT  # ~/.hermes/chess/analysis
screen = [json.loads(l) for l in (OUT / "screen.jsonl").read_text().splitlines() if l.strip()]
deep = [json.loads(p.read_text()) for p in sorted((OUT / "deep").glob("*.json"))] if (OUT / "deep").exists() else []
for _x in deep:
    for _p in _x["plies"]:
        if _p.get("loss",0) > 1500:
            _p["loss"] = 1500  # clamp mate-driven losses

rep = {}

# ---------- A. all rapid games (depth 12 screen) ----------
rep["n_games"] = len(screen)
rep["outcomes"] = dict(Counter(r["outcome"] for r in screen))
rep["by_year"] = {}
for y in sorted({(r["date"] or "")[:4] for r in screen}):
    rs = [r for r in screen if (r["date"] or "")[:4] == y]
    rep["by_year"][y] = dict(n=len(rs), outcomes=dict(Counter(r["outcome"] for r in rs)),
                             acc=round(st.mean(r["user_acc"] for r in rs if r["user_acc"]), 1),
                             opp_acc=round(st.mean(r["opp_acc"] for r in rs if r["opp_acc"]), 1))
rep["by_colour"] = {}
for col in (True, False):
    rs = [r for r in screen if r["me_white"] == col]
    rep["by_colour"]["white" if col else "black"] = dict(
        n=len(rs), outcomes=dict(Counter(r["outcome"] for r in rs)),
        acc=round(st.mean(r["user_acc"] for r in rs if r["user_acc"]), 1))
rep["by_tc"] = {}
for tc in sorted({r["time_control"] for r in screen}):
    rs = [r for r in screen if r["time_control"] == tc]
    rep["by_tc"][tc] = dict(n=len(rs), outcomes=dict(Counter(r["outcome"] for r in rs)),
                            acc=round(st.mean(r["user_acc"] for r in rs if r["user_acc"]), 1))
rep["acc_all"] = round(st.mean(r["user_acc"] for r in screen if r["user_acc"]), 1)
rep["acc_med"] = round(st.median([r["user_acc"] for r in screen if r["user_acc"]]), 1)
rep["opp_acc_all"] = round(st.mean(r["opp_acc"] for r in screen if r["opp_acc"]), 1)
rep["phase_acc_all"] = {}
for ph in ("opening", "middlegame", "endgame"):
    v = [r["user_phase_acc"][ph] for r in screen if r.get("user_phase_acc") and r["user_phase_acc"].get(ph)]
    rep["phase_acc_all"][ph] = round(st.mean(v), 1) if v else None
rep["marks_per_game"] = {k: round(st.mean((r["user_marks"] or {}).get(k, 0) for r in screen), 2)
                         for k in ("blunder", "mistake", "inaccuracy")}
rep["marks_per_game_opp"] = {k: round(st.mean((r["opp_marks"] or {}).get(k, 0) for r in screen), 2)
                             for k in ("blunder", "mistake", "inaccuracy")}
rep["phase_blunders_per_game"] = {
    ph: round(st.mean((r.get("user_blunders_by_phase") or {}).get(ph, 0) for r in screen), 2)
    for ph in ("opening", "middlegame", "endgame")}

# collapses / comebacks on all screen games
rep["collapses"] = sum(1 for r in screen if r["outcome"] != "W" and (r.get("ucp_max") or -99999) >= 300)
rep["collapses_lost"] = sum(1 for r in screen if r["outcome"] == "L" and (r.get("ucp_max") or -99999) >= 300)
rep["comebacks_win"] = sum(1 for r in screen if r["outcome"] == "W" and (r.get("ucp_min") or 99999) <= -300)
rep["winning_games"] = sum(1 for r in screen if (r.get("ucp_max") or -99999) >= 300)
rep["losing_games"] = sum(1 for r in screen if (r.get("ucp_min") or 99999) <= -300)
rep["wins"] = sum(1 for r in screen if r["outcome"] == "W")

# openings by family (all games)
def fam(o):
    o = (o or "").lower()
    for k in ("caro kann", "italian", "evans", "kings pawn", "philidor", "petrov", "sicilian",
              "french", "scandinavian", "four knights", "vienna", "london", "modern", "pirc",
              "king's indian", "queens gambit", "alapin", "bird", "english", "reti", "ruy lopez"):
        if k in o:
            return k
    return "other"
byfam = defaultdict(list)
for r in screen:
    byfam[fam(r["opening"])].append(r)
rep["openings"] = {}
for f, rs in sorted(byfam.items(), key=lambda kv: -len(kv[1])):
    if len(rs) < 4:
        continue
    w = sum(1 for r in rs if r["outcome"] == "W")
    l = sum(1 for r in rs if r["outcome"] == "L")
    d = len(rs) - w - l
    rep["openings"][f] = dict(n=len(rs), W=w, L=l, D=d,
                              acc=round(st.mean(r["user_acc"] for r in rs if r["user_acc"]), 1))
# openings by colour
for col in ("white", "black"):
    d2 = defaultdict(list)
    for r in screen:
        if (col == "white") == r["me_white"]:
            d2[fam(r["opening"])].append(r)
    rep[f"openings_{col}"] = {f: dict(n=len(rs),
                                      score=round((sum(1 for r in rs if r["outcome"] == "W") + 0.5 * sum(1 for r in rs if r["outcome"] == "D")) / len(rs), 2))
                               for f, rs in sorted(d2.items(), key=lambda kv: -len(kv[1]))[:10] if len(rs) >= 3}

# termination
rep["termination"] = dict(Counter((r.get("termination") or "").split(" won by ")[-1].split(" ")[0] if "won by" in (r.get("termination") or "") else "?" for r in screen))

# ---------- B. deep 100 ----------
if deep:
    d = deep
    rep["deep_n"] = len(d)
    rep["deep_acc"] = round(st.mean(x["user_acc"] for x in d if x["user_acc"]), 1)
    rep["deep_acc_median"] = round(st.median([x["user_acc"] for x in d if x["user_acc"]]), 1)
    rep["deep_opp_acc"] = round(st.mean(x["opp_acc"] for x in d if x["opp_acc"]), 1)
    rep["deep_marks"] = {k: round(st.mean(x["user_marks"][k] for x in d), 2) for k in ("blunder", "mistake", "inaccuracy")}
    rep["deep_marks_opp"] = {k: round(st.mean(x["opp_marks"][k] for x in d), 2) for k in ("blunder", "mistake", "inaccuracy")}
    rep["deep_phase_acc"] = {ph: round(st.mean([x["user_acc_phase"][ph] for x in d if x["user_acc_phase"].get(ph)]), 1)
                             for ph in ("opening", "middlegame", "endgame")}
    rep["deep_phase_marks"] = {ph: round(st.mean(x["user_marks"][k] for x in d for k in [ph]), 2) for ph in ()}  # placeholder
    # blunders by move-number band
    band = Counter(); bandn = Counter()
    for x in d:
        for p in x["plies"]:
            if p["is_me"] and p["label"] in ("blunder", "mistake"):
                b = (p["move_no"] - 1) // 10 * 10
                band[b] += 1
            if p["is_me"]:
                bandn[(p["move_no"] - 1) // 10 * 10] += 1
    rep["errors_by_moveband"] = {f"{k}-{k + 9}": band[k] for k in sorted(band)}
    rep["moves_by_moveband"] = {f"{k}-{k + 9}": bandn[k] for k in sorted(bandn)}
    # phase blunders per game
    rep["deep_phase_blunders"] = {ph: round(st.mean(x["user_blunders_by_phase"][ph] for x in d), 2)
                                  for ph in ("opening", "middlegame", "endgame")}

    # time usage: from clocks in deep plies
    def tc_of(x):
        tcs = x["meta"]["time_control"]
        try:
            base, inc = (tcs.split("+") + ["0"])[:2]
            return int(base), int(float(inc))
        except Exception:
            return None, 0
    spent_opening, spent_mid, spent_end = [], [], []
    time_pressure = 0  # games where user < 60s with > 15 moves still to play
    for x in d:
        base, inc = tc_of(x)
        last = base
        me_plies = [p for p in x["plies"] if p["is_me"] and p["clk"] is not None]
        for idx, p in enumerate(me_plies):
            spent = max(0, (last + inc) - p["clk"]) if inc else max(0, last - p["clk"])
            last = p["clk"]
            if p["phase"] == "opening":
                spent_opening.append(spent)
            elif p["phase"] == "middlegame":
                spent_mid.append(spent)
            else:
                spent_end.append(spent)
            if p["clk"] < 60 and len(me_plies) - idx > 15:
                time_pressure += 1
                break
    rep["time_spent_mean"] = dict(opening=round(st.mean(spent_opening), 1) if spent_opening else None,
                                  middlegame=round(st.mean(spent_mid), 1) if spent_mid else None,
                                  endgame=round(st.mean(spent_end), 1) if spent_end else None)
    rep["time_pressure_games"] = time_pressure

    # find the largest user blunders
    big = []
    for x in d:
        for p in x["plies"]:
            if p["is_me"] and p["label"]:
                big.append(dict(date=x["meta"]["date"], opening=x["meta"]["opening"], outcome=x["meta"]["outcome"],
                                me_white=x["me_white"] if "me_white" in x else x["meta"]["me_white"],
                                move_no=p["move_no"], san=p["san"], loss=p["loss"], cp_after=p["cp_after"],
                                phase=p["phase"], best=p["best"], alts=p.get("multipv"),
                                uuid=x["uuid"]))
    big.sort(key=lambda b: -b["loss"])
    rep["top_blunders"] = big[:25]

    # opponent blunder → did user capitalise?
    cap_miss = 0; cap_take = 0; opp_bl = 0
    for x in d:
        ps = x["plies"]
        for i, p in enumerate(ps):
            if p["is_me"] or p["label"] != "blunder":
                continue
            opp_bl += 1
            if i + 1 >= len(ps):
                continue
            nxt = ps[i + 1]
            if nxt["is_me"]:
                # did the user's reply keep the gain (loss < 80)?
                if nxt["loss"] < 80:
                    cap_take += 1
                else:
                    cap_miss += 1
    rep["opp_blunders"] = opp_bl
    rep["opp_blunder_taken"] = cap_take
    rep["opp_blunder_missed"] = cap_miss

    # conversion: user reached +300 (winning) — did he win?
    conv_try = conv_ok = 0
    for x in d:
        if max(x["ucp"]) >= 300:
            conv_try += 1
            if x["meta"]["outcome"] == "W":
                conv_ok += 1
    rep["conversion"] = dict(reached_winning=conv_try, converted=conv_ok)

(OUT / "aggregate.json").write_text(json.dumps(rep, indent=1, default=str))
print(json.dumps({k: v for k, v in rep.items() if k not in ("top_blunders",)}, indent=1, default=str)[:6000])
print("\nTOP BLUNDERS:")
for b in rep.get("top_blunders", [])[:15]:
    print(f'  {b["date"]} {b["outcome"]} {b["move_no"]}{"." if b["me_white"] else "..."} {b["san"]:<7} '
          f'-{b["loss"]/100:.2f}  {b["phase"]:<10} best={b["best"]}  ({b["opening"][:40]})')
