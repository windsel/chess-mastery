#!/usr/bin/env python3
"""Stage 1 — shallow screen (default depth 12) of ALL rapid games.

Writes analysis/screen.jsonl — one JSON line per game, resumable (skips uuids already done).
"""
import argparse
import json
import sys
import time
from multiprocessing import Pool

import chess.engine
import chess.pgn

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from rapid_lib import (DATA, OUT, STOCKFISH, USER, classify, game_meta, load_rapid,
                       move_accuracy, parse_pgn, phase_of)


def analyse_game(args):
    g, depth, threads = args
    import chess, io
    meta = game_meta(g)
    game, plies = parse_pgn(g["pgn"])
    eng = chess.engine.SimpleEngine.popen_uci(STOCKFISH)
    eng.configure({"Threads": threads, "Hash": 128})
    board = game.board()
    cps = []
    for pl in plies:
        info = eng.analyse(board, chess.engine.Limit(depth=depth))
        cps.append(info["score"].white().score(mate_score=10000))
        board.push(chess.Move.from_uci(pl["uci"]))
    info = eng.analyse(board, chess.engine.Limit(depth=depth))
    cps.append(info["score"].white().score(mate_score=10000))
    eng.quit()

    me_white = meta["me_white"]
    n = len(plies)
    uacc, oacc = [], []
    acc_u = {"blunder": 0, "mistake": 0, "inaccuracy": 0}
    acc_o = {"blunder": 0, "mistake": 0, "inaccuracy": 0}
    uacc_phase = {"opening": [], "middlegame": [], "endgame": []}
    ubl_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    obl_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    worst_u = None
    worst_o = None
    # replay board state for phase
    b = game.board()
    for i, pl in enumerate(plies):
        ph = phase_of(b, i + 1)
        before = cps[i] if pl["mover_white"] else -cps[i]  # mover's POV
        after = cps[i + 1] if pl["mover_white"] else -cps[i + 1]
        loss = max(0.0, before - after)
        a = move_accuracy(before, after)
        if (pl["mover_white"] == me_white):
            uacc.append(a)
            uacc_phase[ph].append(a)
            c = classify(loss)
            if c:
                acc_u[c] += 1
            if c == "blunder":
                ubl_phase[ph] += 1
            if worst_u is None or loss > worst_u[0]:
                worst_u = (round(loss), pl["move_no"], pl["mover_white"], pl["san"], i + 1)
        else:
            oacc.append(a)
            c = classify(loss)
            if c:
                acc_o[c] += 1
            if c == "blunder":
                obl_phase[ph] += 1
            if worst_o is None or loss > worst_o[0]:
                worst_o = (round(loss), pl["move_no"], pl["mover_white"], pl["san"], i + 1)
        b.push(chess.Move.from_uci(pl["uci"]))

    # cps from the user's point of view
    ucp = [c if me_white else -c for c in cps]
    # clock summary from PGN clk comments (seconds remaining after each move)
    my_clks = [pl["clk"] for pl in plies if pl["mover_white"] == me_white and pl["clk"] is not None]
    opp_clks = [pl["clk"] for pl in plies if pl["mover_white"] != me_white and pl["clk"] is not None]

    rec = dict(
        uuid=meta["uuid"], date=meta["date"], time_control=meta["time_control"],
        eco=meta["eco"], opening=meta["opening"], outcome=meta["outcome"],
        me_white=me_white, my_rating=meta["my_rating"], opp_rating=meta["opp_rating"],
        opp=meta["opp"], termination=meta["termination"],
        n_plies=n, cc_acc=meta["cc_accuracy"], cc_acc_opp=meta["cc_accuracy_opp"],
        user_acc=round(sum(uacc) / len(uacc), 1) if uacc else None,
        opp_acc=round(sum(oacc) / len(oacc), 1) if oacc else None,
        user_marks=acc_u, opp_marks=acc_o,
        user_blunders_by_phase=ubl_phase, opp_blunders_by_phase=obl_phase,
        user_phase_acc={k: (round(sum(v) / len(v), 1) if v else None) for k, v in uacc_phase.items()},
        worst_user=worst_u, worst_opp=worst_o,
        ucp_min=min(ucp), ucp_max=max(ucp),
        ucp=[int(c) for c in ucp],
        my_clock_end=my_clks[-1] if my_clks else None,
        my_clock_min=min(my_clks) if my_clks else None,
        opp_clock_end=opp_clks[-1] if opp_clks else None,
    )
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--depth", type=int, default=12)
    ap.add_argument("--workers", type=int, default=9)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "screen.jsonl"
    done = set()
    if out.exists():
        for line in out.read_text().splitlines():
            if line.strip():
                done.add(json.loads(line)["uuid"])
    games = load_rapid()
    todo = [g for g in games if g["uuid"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(games)} rapid, {len(done)} already screened, {len(todo)} to go", flush=True)
    t0 = time.time()
    with open(out, "a") as fh, Pool(args.workers) as pool:
        for i, rec in enumerate(pool.imap_unordered(analyse_game, [(g, args.depth, args.threads) for g in todo], chunksize=1)):
            fh.write(json.dumps(rec) + "\n")
            fh.flush()
            if (i + 1) % 10 == 0:
                print(f"  {i + 1}/{len(todo)}  ({time.time() - t0:.0f}s)", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
