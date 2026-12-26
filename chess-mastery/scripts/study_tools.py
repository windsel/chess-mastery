#!/usr/bin/env python3
"""Small helper for Lichess studies (study:write scope).

    study_tools.py create "Name" [--visibility unlisted] [--computer nobody] ...
    study_tools.py import <studyId> <file.pgn> [--mode gamebook] [--orientation white]
    study_tools.py export <studyId> [--out file.pgn]
    study_tools.py chapters <studyId>
    study_tools.py fetch <studyId> [--out file.pgn]     public study, no token
    study_tools.py byuser <username>                    public study list (NDJSON)
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://lichess.org"
TOKEN = Path.home() / ".hermes" / "chess" / "lichess_token.txt"


def tok():
    return TOKEN.read_text().strip().splitlines()[0].strip()


def post(path, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(BASE + path, data=body, method="POST",
                                 headers={"Authorization": "Bearer " + tok(),
                                          "Content-Type": "application/x-www-form-urlencoded",
                                          "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def get(path, accept="application/json"):
    req = urllib.request.Request(BASE + path, headers={"Authorization": "Bearer " + tok(), "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def cmd_create(a):
    data = {"name": a.name, "visibility": a.visibility, "computer": a.computer,
            "explorer": a.explorer, "cloneable": a.cloneable, "shareable": a.shareable,
            "chat": a.chat, "sticky": "true" if a.sticky else "false",
            "description": "false"}
    code, txt = post("/api/study", data)
    print(code, txt[:400])
    try:
        print("https://lichess.org/study/" + json.loads(txt)["id"])
    except Exception:
        pass


def cmd_import(a):
    pgn = Path(a.file).read_text()
    data = {"pgn": pgn}
    if a.mode:
        data["mode"] = a.mode
    if a.orientation:
        data["orientation"] = a.orientation
    if a.name:
        data["name"] = a.name
    if a.variant:
        data["variant"] = a.variant
    code, txt = post(f"/api/study/{a.study}/import-pgn", data)
    print(code, txt[:800])


def cmd_export(a):
    code, txt = get(f"/api/study/{a.study}.pgn", "application/x-chess-pgn")
    if a.out:
        Path(a.out).write_text(txt)
        print("wrote", a.out, len(txt), "bytes")
    else:
        print(txt[:3000])


def cmd_chapters(a):
    code, txt = get(f"/api/study/{a.study}.pgn", "application/x-chess-pgn")
    names = re.findall(r'\[ChapterName "([^"]*)"\]', txt)
    chs = re.findall(r'\[ChapterId "([^"]*)"\]', txt)
    print("chapters:", len(names))
    for i, (n, c) in enumerate(zip(names, chs), 1):
        print(f" {i}. {c} {n}")


def get_public(path, accept="application/x-chess-pgn"):
    """No-auth GET for public content (study PGN, user study list)."""
    req = urllib.request.Request(BASE + path, headers={"Accept": accept, "User-Agent": "hermes-chess"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def cmd_fetch(a):
    txt = get_public(f"/api/study/{a.study}.pgn")
    if a.out:
        Path(a.out).write_text(txt)
        print("wrote", a.out, len(txt), "bytes")
    else:
        print(txt[:3000])
    names = re.findall(r'\[ChapterName "([^"]*)"\]', txt)
    print("chapters:", len(names))
    for i, n in enumerate(names, 1):
        print(f" {i}. {n}")


def cmd_byuser(a):
    txt = get_public(f"/api/study/by/{a.user}", "application/x-ndjson")
    for line in txt.strip().splitlines():
        try:
            d = json.loads(line)
            print(d["id"], d["name"][:110])
        except Exception:
            pass


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("create")
    p.add_argument("name")
    p.add_argument("--visibility", default="unlisted")
    p.add_argument("--computer", default="nobody")
    p.add_argument("--explorer", default="nobody")
    p.add_argument("--cloneable", default="owner")
    p.add_argument("--shareable", default="everyone")
    p.add_argument("--chat", default="nobody")
    p.add_argument("--sticky", action="store_true", default=True)
    p.set_defaults(fn=cmd_create)
    p = sub.add_parser("import")
    p.add_argument("study")
    p.add_argument("file")
    p.add_argument("--mode", default="gamebook")
    p.add_argument("--orientation", default=None)
    p.add_argument("--name", default=None)
    p.add_argument("--variant", default=None)
    p.set_defaults(fn=cmd_import)
    p = sub.add_parser("export")
    p.add_argument("study")
    p.add_argument("--out", default=None)
    p.set_defaults(fn=cmd_export)
    p = sub.add_parser("chapters")
    p.add_argument("study")
    p.set_defaults(fn=cmd_chapters)
    p = sub.add_parser("fetch")  # public study PGN, no token needed
    p.add_argument("study")
    p.add_argument("--out", default=None)
    p.set_defaults(fn=cmd_fetch)
    p = sub.add_parser("byuser")  # public study list of an author (e.g. lichess)
    p.add_argument("user")
    p.set_defaults(fn=cmd_byuser)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
