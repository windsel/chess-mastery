#!/usr/bin/env python3
"""Stage 2 — deep analysis (depth 25, MultiPV 1 pass + MultiPV 3 on flagged moves).

Reads analysis/selected.json (list of uuids) and writes analysis/deep/<uuid>.json.
Resumable: existing results are skipped.
"""
import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import chess
import chess.engine

sys.path.insert(0, str(Path(__file__).parent))
from rapid_lib import OUT, STOCKFISH, classify, game_meta, load_rapid, move_accuracy, parse_pgn, phase_of


def san_of(board, mv):
    try:
        return board.san(mv)
    except Exception:
        return mv.uci() if mv else None


def analyse_one(args):
    g, depth, threads, hash_mb, outname = args
    uid = g["uuid"]
    meta = game_meta(g)
    game, plies = parse_pgn(g["pgn"])
    me_white = meta["me_white"]

    eng = chess.engine.SimpleEngine.popen_uci(STOCKFISH)
    eng.configure({"Threads": threads, "Hash": hash_mb})

    board = game.board()
    pos = []  # per ply: dict(cp_before, best_before, cp_after, best_after)
    cps = []
    best_moves = []
    for i, pl in enumerate(plies):
        info = eng.analyse(board, chess.engine.Limit(depth=depth))
        sc = info["score"].white().score(mate_score=10000)
        cps.append(sc)
        bm = info.get("pv", [None])[0]
        best_moves.append(san_of(board, bm) if bm else None)
        board.push(chess.Move.from_uci(pl["uci"]))
    info = eng.analyse(board, chess.engine.Limit(depth=depth))
    cps.append(info["score"].white().score(mate_score=10000))
    best_moves.append(None)

    # second pass: MultiPV 3 on flagged positions (loss >= 50 for the mover)
    multipv = {}
    b = game.board()
    for i, pl in enumerate(plies):
        before = cps[i] if pl["mover_white"] else -cps[i]
        after = cps[i + 1] if pl["mover_white"] else -cps[i + 1]
        loss = max(0.0, before - after)
        if loss >= 50:
            info = eng.analyse(b, chess.engine.Limit(depth=depth), multipv=3)
            if isinstance(info, dict):
                info = [info]
            alts = []
            for li in info:
                mv = li.get("pv", [None])[0]
                sc = li["score"].white().score(mate_score=10000)
                # score from mover's POV
                sc_m = sc if pl["mover_white"] else -sc
                alts.append(dict(move=san_of(b, mv) if mv else None, cp=int(sc_m) if sc_m is not None else None,
                                 loss=round(max(0.0, before - (sc_m if sc_m is not None else before)))))
            multipv[i] = alts
        b.push(chess.Move.from_uci(pl["uci"]))
    eng.quit()

    # per-ply records
    b = game.board()
    out_plies = []
    uacc, oacc = [], []
    uacc_phase = {"opening": [], "middlegame": [], "endgame": []}
    marks_u = {"blunder": 0, "mistake": 0, "inaccuracy": 0}
    marks_o = {"blunder": 0, "mistake": 0, "inaccuracy": 0}
    marks_u_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    marks_o_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    for i, pl in enumerate(plies):
        ph = phase_of(b, i + 1)
        before = cps[i] if pl["mover_white"] else -cps[i]
        after = cps[i + 1] if pl["mover_white"] else -cps[i + 1]
        loss = max(0.0, before - after)
        a = move_accuracy(before, after)
        lab = classify(loss)
        is_me = (pl["mover_white"] == me_white)
        if is_me:
            uacc.append(a)
            uacc_phase[ph].append(a)
            if lab:
                marks_u[lab] += 1
            if lab == "blunder":
                marks_u_phase[ph] += 1
        else:
            oacc.append(a)
            if lab:
                marks_o[lab] += 1
            if lab == "blunder":
                marks_o_phase[ph] += 1
        out_plies.append(dict(
            i=i, move_no=pl["move_no"], san=pl["san"], mover_white=pl["mover_white"],
            is_me=is_me, phase=ph, clk=pl["clk"], cp_before=int(before), cp_after=int(after),
            loss=int(loss), label=lab, acc=round(a, 1),
            best=best_moves[i], multipv=[{k: (round(v) if k == "loss" else v) for k, v in x.items()} for x in multipv.get(i, [])],
        ))
        b.push(chess.Move.from_uci(pl["uci"]))

    ucp = [c if me_white else -c for c in cps]
    rec = dict(
        uuid=uid, meta=meta, n_plies=len(plies), depth=depth,
        cps_white=[int(c) for c in cps], ucp=ucp,
        user_acc=round(sum(uacc) / len(uacc), 1) if uacc else None,
        opp_acc=round(sum(oacc) / len(oacc), 1) if oacc else None,
        user_acc_phase={k: (round(sum(v) / len(v), 1) if v else None) for k, v in uacc_phase.items()},
        user_marks=marks_u, opp_marks=marks_o,
        user_blunders_by_phase=marks_u_phase, opp_blunders_by_phase=marks_o_phase,
        plies=out_plies,
    )
    OUT.joinpath(outname).mkdir(parents=True, exist_ok=True)
    (OUT / outname / f"{uid}.json").write_text(json.dumps(rec))
    return uid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--depth", type=int, default=25)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--hash", type=int, default=512)
    ap.add_argument("--selected", default="selected.json")
    ap.add_argument("--outdir", default="deep")
    args = ap.parse_args()

    sel = json.loads((OUT / args.selected).read_text())
    games = {g["uuid"]: g for g in load_rapid()}
    todo = [games[u] for u in sel if not (OUT / args.outdir / f"{u}.json").exists()]
    print(f"{len(sel)} selected, {len(sel) - len(todo)} done, {len(todo)} to go", flush=True)
    t0 = time.time()
    with Pool(args.workers) as pool:
        for k, uid in enumerate(pool.imap_unordered(analyse_one, [(g, args.depth, args.threads, args.hash, args.outdir) for g in todo], chunksize=1)):
            if (k + 1) % 5 == 0:
                print(f"  {k + 1}/{len(todo)} ({time.time() - t0:.0f}s)", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
