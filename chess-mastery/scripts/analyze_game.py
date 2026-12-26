#!/usr/bin/env python3
"""Analyse a chess game with Stockfish and report the critical moments.

Usage (invoke through the `terminal` tool):
  /usr/bin/python3 analyze_game.py --games ~/.hermes/chess/data/games-YYYY-MM.json --last
  /usr/bin/python3 analyze_game.py --games <file> --index 2 --depth 16
  /usr/bin/python3 analyze_game.py --pgn game.pgn
  /usr/bin/python3 analyze_game.py --games <file> --last --json out.json

Needs python-chess (installed for /usr/bin/python3) and Stockfish 19 at ~/.local/bin/stockfish.
Eval is always converted to White's point of view; loss is measured for the mover.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import chess
import chess.engine
import chess.pgn

STOCKFISH = Path.home() / ".local/bin/stockfish"
MATE = 10000.0


def win_pct(cp: float) -> float:
    return 50.0 + 50.0 * (2.0 / (1.0 + math.exp(-0.00368208 * cp)) - 1.0)


def accuracy(wb: float, wa: float) -> float:
    a = 103.1668 * math.exp(-0.04354 * (wb - wa)) - 3.1669
    return max(0.0, min(100.0, a))


def fmt_cp(cp: float) -> str:
    if abs(cp) >= MATE - 100:
        return "#" if cp > 0 else "-#"
    return f"{cp / 100:+.2f}"


def classify(loss: float) -> str | None:
    if loss >= 250:
        return "blunder"
    if loss >= 100:
        return "mistake"
    if loss >= 50:
        return "inaccuracy"
    return None


def load_game(args) -> chess.pgn.Game:
    if args.pgn:
        with open(args.pgn) as fh:
            game = chess.pgn.read_game(fh)
        if game is None:
            sys.exit("could not parse pgn")
        return game
    data = json.loads(Path(args.games).expanduser().read_text())
    if isinstance(data, dict):
        data = data.get("games", [data])
    if not data:
        sys.exit("no games in file")
    idx = -1 if args.last else args.index
    g = data[idx]
    pgn = g["pgn"] if isinstance(g, dict) else g
    game = chess.pgn.read_game(io_string(pgn))
    if game is None:
        sys.exit("could not parse pgn from games json")
    return game


def io_string(s: str):
    import io
    return io.StringIO(s)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pgn")
    ap.add_argument("--games")
    ap.add_argument("--index", type=int, default=-1)
    ap.add_argument("--last", action="store_true")
    ap.add_argument("--depth", type=int, default=14)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--json")
    ap.add_argument("--top", type=int, default=12, help="max. critical moments to print")
    args = ap.parse_args()

    game = load_game(args)
    h = game.headers
    print(f"{h.get('White')} vs {h.get('Black')}  {h.get('Date')}  {h.get('Result')}  "
          f"{h.get('TimeControl')}  {h.get('ECO')}")
    opening = h.get("ECOUrl", "")
    if opening:
        print("Opening:", opening.rsplit("/", 1)[-1].replace("-", " "))

    eng = chess.engine.SimpleEngine.popen_uci(str(STOCKFISH))
    eng.configure({"Threads": args.threads, "Hash": 256})

    board = game.board()
    moves = list(game.mainline_moves()) if game is not None else list(board.move_stack)

    def ev(b: chess.Board) -> tuple[float, str]:
        info = eng.analyse(b, chess.engine.Limit(depth=args.depth))
        sc = info["score"].white()
        cp = sc.score(mate_score=MATE)
        best = info.get("pv", [None])[0]
        best_san = b.san(best) if best is not None else ""
        return float(cp), best_san

    prev_cp, prev_best = ev(board)
    moments = []
    acc = {True: [], False: []}  # True = white
    for i, mv in enumerate(moves, 1):
        mover_white = board.turn == chess.WHITE
        san = board.san(mv)
        move_no = board.fullmove_number
        board.push(mv)
        cur_cp, cur_best = ev(board)
        # loss from the mover's point of view
        if mover_white:
            loss = prev_cp - cur_cp
        else:
            loss = cur_cp - prev_cp
        loss = max(0.0, loss)
        a = accuracy(win_pct(prev_cp if mover_white else -prev_cp),
                     win_pct(cur_cp if mover_white else -cur_cp))
        acc[mover_white].append(a)
        label = classify(loss)
        if label:
            moments.append(dict(ply=i, move_no=move_no, side="W" if mover_white else "B",
                                move=san, loss=loss, label=label, eval_after=cur_cp,
                                best=prev_best, played_eval=cur_cp))
        prev_cp, prev_best = cur_cp, cur_best
    eng.quit()

    def mean(x):
        return sum(x) / len(x) if x else 0.0

    print(f"\nAccuracy (depth {args.depth}): White {mean(acc[True]):.1f}% | Black {mean(acc[False]):.1f}%")
    counts = {}
    for m in moments:
        counts[m["label"]] = counts.get(m["label"], 0) + 1
    print("Marks:", ", ".join(f"{v} {k}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])) or "clean game")

    moments.sort(key=lambda m: -m["loss"])
    print(f"\nMost costly moments (top {args.top}):")
    for m in moments[: args.top]:
        print(f"  {m['move_no']:>3}{'.' if m['side'] == 'W' else '...'} {m['move']:<7} {m['label']:<10} "
              f"-{m['loss'] / 100:.2f}  eval {fmt_cp(m['eval_after'])}  (better: {m['best'] or '?'})")

    if args.json:
        Path(args.json).write_text(json.dumps(dict(
            white=h.get("White"), black=h.get("Black"), date=h.get("Date"),
            accuracy_white=mean(acc[True]), accuracy_black=mean(acc[False]),
            moments=moments), indent=1))
        print("wrote", args.json)


if __name__ == "__main__":
    main()
