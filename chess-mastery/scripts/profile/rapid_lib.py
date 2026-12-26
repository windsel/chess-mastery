"""Shared helpers for the rapid-game profiling pipeline (python-chess 2.1).

Env: CHESS_USER (chess.com username, required), CHESS_HOME (default ~/.hermes/chess —
holds data/ and analysis/), STOCKFISH (default: `stockfish` on PATH).
"""
import io
import json
import glob
import math
import re
from pathlib import Path

import chess
import chess.pgn

import os

USER = os.environ.get("CHESS_USER", "")
CHESS_HOME = Path(os.environ.get("CHESS_HOME", str(Path.home() / ".hermes" / "chess")))
DATA = CHESS_HOME / "data"
OUT = CHESS_HOME / "analysis"
STOCKFISH = os.environ.get("STOCKFISH", "stockfish")
MATE = 10000.0

CLK_RE = re.compile(r"\[%clk\s+(\d+):(\d+):(\d+(?:\.\d+)?)\]")


def load_rapid():
    if not USER:
        raise SystemExit("set CHESS_USER=<your chess.com username>")

    """All rapid games from the cached chess.com JSON files, oldest first."""
    games = []
    for f in sorted(DATA.glob("games-*.json")):
        for g in json.load(open(f)):
            if g.get("time_class") != "rapid":
                continue
            games.append(g)
    games.sort(key=lambda g: g.get("end_time", 0))
    return games


def hdr(g):
    return dict(re.findall(r'\[(\w+) "([^"]*)"\]', g["pgn"][:1600]))


def game_meta(g):
    h = hdr(g)
    w = (g.get("white") or {}).get("username", "")
    b = (g.get("black") or {}).get("username", "")
    me_white = w.lower() == USER
    res = h.get("Result", "")
    if res == "1/2-1/2":
        out = "D"
    elif (res == "1-0") == me_white:
        out = "W"
    else:
        out = "L"
    return dict(
        uuid=g.get("uuid"), url=g.get("url"), date=h.get("Date"), utctime=h.get("UTCTime"),
        time_control=h.get("TimeControl", g.get("time_control")),
        eco=h.get("ECO", ""), opening=(g.get("eco") or "").rsplit("/", 1)[-1].replace("-", " "),
        result=res, outcome=out, me_white=me_white,
        white=w, black=b,
        my_rating=(g.get("white") if me_white else g.get("black") or {}).get("rating"),
        opp_rating=(g.get("black") if me_white else g.get("white") or {}).get("rating"),
        opp=(b if me_white else w),
        termination=h.get("Termination", ""),
        end_time=g.get("end_time", 0),
        cc_accuracy=(g.get("accuracies") or {}).get("white" if me_white else "black"),
        cc_accuracy_opp=(g.get("accuracies") or {}).get("black" if me_white else "white"),
        n_moves=h.get("CurrentPosition") and None,
    )


def parse_pgn(pgn):
    """-> (game, list of plies: dict(san, uci, mover_white, move_no, clk_after, comment))"""
    game = chess.pgn.read_game(io.StringIO(pgn))
    board = game.board()
    plies = []
    node = game
    while node.variations:
        node = node.variations[0]
        mv = node.move
        san = board.san(mv)
        board.push(mv)
        clk = None
        cm = getattr(node, "comments", None)
        if cm is None:
            cm = getattr(node, "comment", "") or ""
        comment = cm if isinstance(cm, str) else " ".join(cm)
        m = CLK_RE.search(comment)
        if m:
            clk = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        plies.append(dict(
            san=san, uci=mv.uci(), mover_white=(not board.turn),
            move_no=board.fullmove_number, clk=clk, comment=comment,
        ))
    return game, plies


def win_pct(cp):
    cp = max(-MATE, min(MATE, cp))
    return 50.0 + 50.0 * (2.0 / (1.0 + math.exp(-0.00368208 * cp)) - 1.0)


def move_accuracy(cp_before, cp_after):
    """Lichess-style accuracy for one move; cps are from the mover's point of view."""
    w0, w1 = win_pct(cp_before), win_pct(cp_after)
    if w1 > w0:
        return 100.0
    a = 103.1668 * math.exp(-0.04354 * (w0 - w1)) - 3.1669
    return max(0.0, min(100.0, a))


def classify(loss):
    if loss >= 250:
        return "blunder"
    if loss >= 100:
        return "mistake"
    if loss >= 50:
        return "inaccuracy"
    return None


def material(b):
    """(total non-pawn value both sides, own non-pawn for white, for black)"""
    v = {chess.QUEEN: 9, chess.ROOK: 5, chess.BISHOP: 3, chess.KNIGHT: 3}
    w = sum(v[p.piece_type] for p in b.piece_map().values() if p.color == chess.WHITE and p.piece_type in v)
    bl = sum(v[p.piece_type] for p in b.piece_map().values() if p.color == chess.BLACK and p.piece_type in v)
    return w + bl, w, bl


def phase_of(board, ply):
    if ply <= 24:
        return "opening"
    tot, _, _ = material(board)
    if tot <= 20 or (not board.queens):
        return "endgame"
    return "middlegame"
