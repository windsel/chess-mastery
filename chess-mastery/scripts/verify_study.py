#!/usr/bin/env python3
"""Vet a public Lichess study before giving it to a student.

    verify_study.py <studyId | file.pgn> [--depth 14] [--limit N] [--json out.json]

Fetches a public study (no auth needed: https://lichess.org/api/study/<id>.pgn), walks every
chapter's mainline, and compares each mainline move to Stockfish. Prints a per-chapter row:

    chapter name                  plies   worst loss   flag

flag = ok (< 100 cp), warn (100-250), BAD (>= 250), or "bad FEN/illegal".
A flagged move is not automatically wrong: a chapter can show a deliberately bad move with a
comment explaining it. Read the comment before rejecting.

Also useful fields: [StudyName], [Annotator] (author URL), [ChapterName], [FEN].
"""
import argparse
import io
import json
import sys
import urllib.request

import chess
import chess.engine
import chess.pgn

STOCKFISH = "stockfish"
MATE = 10000


def cp_of(score):
    """White-POV centipawns from a PovScore (mate clamped to +/-MATE)."""
    if score is None:
        return 0
    w = score.white()
    v = w.score(mate_score=MATE)
    return max(-MATE, min(MATE, v))


def fetch(study_id):
    url = "https://lichess.org/api/study/%s.pgn" % study_id
    req = urllib.request.Request(url, headers={"User-Agent": "hermes-chess-verify"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def load_games(text):
    out = []
    sio = io.StringIO(text)
    while True:
        g = chess.pgn.read_game(sio)
        if g is None:
            break
        out.append(g)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="study id (8 chars) or .pgn file")
    ap.add_argument("--depth", type=int, default=14)
    ap.add_argument("--limit", type=int, default=0, help="max chapters to check")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    text = fetch(a.src) if len(a.src) == 8 and not a.src.endswith(".pgn") else open(a.src, encoding="utf-8", errors="replace").read()
    games = load_games(text)
    if a.limit:
        games = games[:a.limit]

    eng = chess.engine.SimpleEngine.popen_uci(STOCKFISH)
    eng.configure({"Threads": 1, "Hash": 128})
    rows = []
    try:
        for i, g in enumerate(games, 1):
            name = g.headers.get("ChapterName", "?")[:40]
            try:
                board = g.board()
            except Exception as e:
                rows.append({"i": i, "name": name, "plies": 0, "worst": None, "flag": "bad FEN: %s" % e})
                continue
            moves = list(g.mainline_moves())
            worst = (0, None, "")
            ok = True
            prev = cp_of(eng.analyse(board, chess.engine.Limit(depth=a.depth)).get("score"))
            for ply, mv in enumerate(moves, 1):
                if mv not in board.legal_moves:
                    ok = False
                    break
                white_moved = board.turn == chess.WHITE
                board.push(mv)
                cur = cp_of(eng.analyse(board, chess.engine.Limit(depth=a.depth)).get("score"))
                loss = prev - cur if white_moved else cur - prev
                if loss > worst[0]:
                    worst = (loss, ply, mv.uci())
                prev = cur
            flag = "ok" if not ok else ("BAD" if worst[0] >= 250 else "warn" if worst[0] >= 100 else "ok")
            rows.append({"i": i, "name": name, "plies": len(moves), "worst": worst[0],
                         "ply": worst[1], "move": worst[2], "flag": flag})
    finally:
        eng.quit()

    print("%-42s %5s %6s %s" % ("chapter", "plies", "worst", "flag"))
    for r in rows:
        w = "-" if r["worst"] is None else str(r["worst"])
        print("%-42s %5s %6s %s" % (r["name"][:42], r["plies"], w, r["flag"]))
    print("\n%d chapters  ·  worst move: %s  ·  depth %d" % (
        len(rows), max([r["worst"] or 0 for r in rows]) if rows else 0, a.depth))
    if a.json:
        json.dump(rows, open(a.json, "w"), indent=1)
        print("wrote", a.json)
    bad = [r for r in rows if str(r["flag"]).startswith(("BAD", "bad"))]
    print("verdict:", "SUSPECT — read the flagged chapters' comments" if bad else "no engine flag")


if __name__ == "__main__":
    main()
