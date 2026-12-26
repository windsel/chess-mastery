#!/usr/bin/env python3
"""Spaced-repetition position deck for chess-mastery lessons.

Every lesson's practice set and the review queue live in references/deck.json.
The teacher adds the positions of a lesson's theme, runs `due` at the start of
each lesson chat (warm-up) and writes the result of each attempt back.

    deck.py add --lesson 2 --motif fork --fen "..." --line "Nd6+ Kf8 Nxf5" \
                --source "Lichess Practice: fork" --note "knight fork with check"
    deck.py import-puzzles fork_puzzles.json --lesson 2 --motif fork
    deck.py due                 # positions due today, oldest first
    deck.py result L02-fork-01 pass
    deck.py result L02-fork-01 fail
    deck.py list --lesson 2
    deck.py stats

Intervals follow the study guide (98 §5): 1 / 3 / 7 / 21 / 45 / 90 days.
A missed position goes back to tomorrow, resets the chain and counts a lapse.
Run with a python that has python-chess installed.
"""
import argparse
import json
import os
import sys
from datetime import date, timedelta
from pathlib import Path

import chess

STEPS = [1, 3, 7, 21, 45, 90]
DEFAULT_DECK = Path(__file__).resolve().parent.parent / "references" / "deck.json"


def deck_path(cli):
    return Path(cli or os.environ.get("CHESS_DECK") or DEFAULT_DECK)


def load(p):
    if not p.exists():
        return {"version": 1, "positions": [], "history": []}
    return json.loads(p.read_text())


def save(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def today():
    return date.today().isoformat()


def add_days(n):
    return (date.today() + timedelta(days=n)).isoformat()


def check_line(fen, line):
    b = chess.Board(fen)
    for san in line:
        m = b.parse_san(san)
        b.push(m)
    return len(line)


def uci_to_san(fen, ucis):
    b = chess.Board(fen)
    out = []
    for u in ucis:
        try:
            m = chess.Move.from_uci(u)
        except ValueError:
            sys.exit(f"bad uci move {u!r}")
        if m not in b.legal_moves:
            sys.exit(f"illegal move {u} in {fen}")
        out.append(b.san(m))
        b.push(m)
    return out


def newest_id(deck, base):
    n = 1
    ids = {p["id"] for p in deck["positions"]}
    while f"{base}-{n:02d}" in ids:
        n += 1
    return f"{base}-{n:02d}"


def cmd_add(a, deck, path):
    fen = a.fen.strip()
    try:
        chess.Board(fen)
    except Exception as e:  # noqa: BLE001
        sys.exit(f"bad fen: {e}")
    line = a.line.split()
    if not line:
        sys.exit("--line is required (SAN moves, space separated)")
    check_line(fen, line)
    if a.id and any(p["id"] == a.id for p in deck["positions"]):
        sys.exit(f"id {a.id} already in the deck")
    pid = a.id or newest_id(deck, f"L{a.lesson:02d}-{a.motif}")
    deck["positions"].append({
        "id": pid,
        "lesson": a.lesson,
        "motif": a.motif,
        "fen": fen,
        "line": line,
        "source": a.source or "",
        "note": a.note or "",
        "added": today(),
        "interval": 0,
        "due": today(),
        "reps": 0,
        "lapses": 0,
        "last": None,
    })
    save(path, deck)


def cmd_import_puzzles(a, deck, path):
    data = json.loads(Path(a.file).read_text())
    added = skipped = 0
    for pz in data:
        pid = f"L{a.lesson:02d}-{a.motif}-{pz['id']}"
        if any(p["id"] == pid for p in deck["positions"]):
            skipped += 1
            continue
        fen = pz["fen"]
        line = uci_to_san(fen, pz["solution"])
        src = f"lichess:{pz['id']}"
        if pz.get("rating"):
            src += f" (r{pz['rating']})"
        deck["positions"].append({
            "id": pid,
            "lesson": a.lesson,
            "motif": a.motif,
            "fen": fen,
            "line": line,
            "source": a.source or src,
            "note": a.note or "",
            "added": today(),
                "interval": 0,
            "due": today(),
            "reps": 0,
            "lapses": 0,
            "last": None,
        })
        added += 1
    save(path, deck)
    print(f"added {added}, skipped {skipped} (already in the deck)")


def cmd_due(a, deck, path):
    t = today()
    rows = [p for p in deck["positions"] if (p.get("due") or t) <= t]
    rows.sort(key=lambda p: (p.get("due") or "", p["id"]))
    if a.count:
        rows = rows[:a.count]
    if not rows:
        print("deck due: nothing due today")
        return
    for p in rows:
        print(f"- {p['id']}  [L{p['lesson']:02d} {p['motif']}]  due {p.get('due')}  "
              f"reps {p.get('reps', 0)} lapses {p.get('lapses', 0)}")
        print(f"  {p['note']}".rstrip())
        print(f"  FEN: {p['fen']}")
        print(f"  line: {' '.join(p['line'])}   ({p.get('source', '')})")
    print(f"\n{len(rows)} due")


def cmd_result(a, deck, path):
    p = next((x for x in deck["positions"] if x["id"] == a.id), None)
    if not p:
        sys.exit(f"no position {a.id}")
    ok = a.result == "pass"
    if ok:
        p["reps"] = p.get("reps", 0) + 1
        p["interval"] = STEPS[min(p["reps"] - 1, len(STEPS) - 1)]
    else:
        p["lapses"] = p.get("lapses", 0) + 1
        p["reps"] = 0
        p["interval"] = 1
    p["last"] = a.result
    p["due"] = add_days(p["interval"])
    deck.setdefault("history", []).append({
        "date": today(), "id": p["id"], "result": a.result,
        "seconds": a.seconds,
    })
    save(path, deck)
    print(f"{p['id']}: {a.result} -> next in {p['interval']} day(s), due {p['due']}")


def cmd_list(a, deck, path):
    rows = deck["positions"]
    if a.lesson is not None:
        rows = [p for p in rows if p["lesson"] == a.lesson]
    if a.motif:
        rows = [p for p in rows if p["motif"] == a.motif]
    if not rows:
        print("deck: no positions match")
        return
    for p in rows:
        print(f"{p['id']:<14} L{p['lesson']:02d} {p['motif']:<10} due {p.get('due')}  "
              f"r{p.get('reps', 0):<2} x{p.get('lapses', 0):<2} {p.get('last') or '-'}  "
              f"{p.get('note', '')}")
    print(f"\n{len(rows)} position(s)")


def cmd_stats(a, deck, path):
    t = today()
    pos = deck["positions"]
    if not pos:
        print("deck is empty")
        return
    due = [p for p in pos if (p.get("due") or t) <= t]
    hist = deck.get("history", [])
    passes = sum(1 for h in hist if h["result"] == "pass")
    fails = sum(1 for h in hist if h["result"] == "fail")
    retention = (passes / (passes + fails) * 100) if (passes + fails) else 0.0
    print(f"positions {len(pos)} | due today {len(due)} | attempts {len(hist)} "
          f"| retention {retention:.0f}% | never missed {sum(1 for p in pos if p.get('lapses', 0) == 0)}")
    by = {}
    for p in pos:
        k = (p["lesson"], p["motif"])
        by.setdefault(k, [0, 0, 0])
        by[k][0] += 1
        by[k][1] += sum(1 for x in pos if x is p and (x.get("due") or t) <= t)
        by[k][2] += p.get("lapses", 0)
    for (les, mot), (n, d, l) in sorted(by.items()):
        print(f"  L{les:02d} {mot:<10} {n:>3} positions, {d:>3} due, {l:>3} lapses")
    misses = [p for p in pos if p.get("lapses", 0) > 0]
    if misses:
        print("most missed:")
        for p in sorted(misses, key=lambda x: -x["lapses"])[:8]:
            print(f"  {p['id']}  x{p['lapses']}  {p.get('note', '')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--deck", help="deck file (default references/deck.json)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("add")
    s.add_argument("--lesson", type=int, required=True)
    s.add_argument("--motif", required=True)
    s.add_argument("--fen", required=True)
    s.add_argument("--line", required=True, help="solution in SAN, space separated")
    s.add_argument("--source", default="")
    s.add_argument("--note", default="")
    s.add_argument("--id")
    s.set_defaults(fn=cmd_add)

    s = sub.add_parser("import-puzzles", help="import a Lichess puzzle JSON list")
    s.add_argument("file")
    s.add_argument("--lesson", type=int, required=True)
    s.add_argument("--motif", required=True)
    s.add_argument("--source", default="")
    s.add_argument("--note", default="")
    s.set_defaults(fn=cmd_import_puzzles)

    s = sub.add_parser("due")
    s.add_argument("--count", type=int)
    s.set_defaults(fn=cmd_due)

    s = sub.add_parser("result")
    s.add_argument("id")
    s.add_argument("result", choices=["pass", "fail"])
    s.add_argument("--seconds", type=int)
    s.set_defaults(fn=cmd_result)

    s = sub.add_parser("list")
    s.add_argument("--lesson", type=int)
    s.add_argument("--motif")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("stats")
    s.set_defaults(fn=cmd_stats)

    a = ap.parse_args()
    path = deck_path(a.deck)
    deck = load(path)
    a.fn(a, deck, path)


if __name__ == "__main__":
    main()
