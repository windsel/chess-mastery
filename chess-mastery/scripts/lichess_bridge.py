#!/usr/bin/env python3
"""Thin bridge between Hermes (the teacher) and the Lichess Bot API.

Token: $LICHESS_TOKEN, or the first line of ~/.hermes/chess/lichess_token.txt

Commands:
  whoami
  upgrade                                   make this account a BOT (irreversible)
  challenge <opponent> [--fen F] [--limit 600] [--inc 0] [--color black|white|random]
            [--rated] [--variant standard]
  accept <challengeId>
  events [--timeout 1800]                   long-poll the account event stream; exit on
                                            challenge / gameStart
  stream <gameId> [--after N] [--timeout 3600]   stream one game; exit when the game
                                            has more than N half-moves (or ends)
  move <gameId> <uci> [--draw]
  chat <gameId> <text> [--room player|spectator]
  show <gameId>                             print the current game snapshot once
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://lichess.org"
TOKEN_FILE = Path.home() / ".hermes" / "chess" / "lichess_token.txt"


def token():
    t = os.environ.get("LICHESS_TOKEN")
    if t:
        return t.strip()
    if TOKEN_FILE.exists():
        return TOKEN_FILE.read_text().strip().splitlines()[0].strip()
    sys.exit("no LICHESS_TOKEN (env or ~/.hermes/chess/lichess_token.txt)")


def api(method, path, data=None, form=False, accept="application/json"):
    url = BASE + path
    headers = {"Authorization": "Bearer " + token(), "Accept": accept}
    body = None
    if data is not None:
        if form:
            body = urllib.parse.urlencode(data).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            body = json.dumps(data).encode()
            headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            return r.status, raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def jcall(method, path, data=None, form=False):
    code, txt = api(method, path, data, form)
    try:
        return code, json.loads(txt)
    except Exception:
        return code, txt


def stream_lines(path, timeout):
    """Yield decoded NDJSON objects from a streaming endpoint."""
    url = BASE + path
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token(),
                                                  "Accept": "application/x-ndjson"})
    deadline = time.time() + timeout
    with urllib.request.urlopen(req, timeout=timeout + 30) as r:
        while time.time() < deadline:
            line = r.readline()
            if not line:
                break
            line = line.decode("utf-8", "replace").strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except Exception:
                continue


def cmd_whoami(a):
    code, j = jcall("GET", "/api/account")
    if isinstance(j, dict):
        j = {k: j.get(k) for k in ("id", "username", "title", "online", "perfs")}
        j["perfs"] = None
    print(code, json.dumps(j))


def cmd_upgrade(a):
    print(jcall("POST", "/api/bot/account/upgrade"))


def cmd_challenge(a):
    data = {
        "rated": "true" if a.rated else "false",
        "clock.limit": a.limit, "clock.increment": a.inc,
        "color": a.color, "variant": "standard",
    }
    if a.fen:
        data["fen"] = a.fen
    code, j = jcall("POST", "/api/challenge/" + urllib.parse.quote(a.opponent), data)
    print(code, json.dumps(j)[:800])


def cmd_accept(a):
    print(jcall("POST", f"/api/challenge/{a.challengeId}/accept"))


def cmd_events(a):
    t0 = time.time()
    code, me = jcall("GET", "/api/account")
    myname = (me or {}).get("username", "") if isinstance(me, dict) else ""
    for ev in stream_lines("/api/stream/event", a.timeout):
        typ = ev.get("type")
        if typ == "challenge":
            ch = ev.get("challenge", {})
            chname = ((ch.get("challenger") or {}).get("name") or "")
            if chname == myname:
                continue  # our own outgoing challenge echo
            accepted = False
            if getattr(a, "auto_accept", False) and (a.only is None or chname == a.only):
                code2, txt = api("POST", "/api/challenge/%s/accept" % ch.get("id"))
                accepted = (code2 == 200)
                print("LICHESS_ACCEPT", code2, txt[:160])
            print("LICHESS_EVENT " + json.dumps({
                "type": "challenge", "id": ch.get("id"),
                "challenger": chname,
                "variant": (ch.get("variant") or {}).get("key"),
                "rated": ch.get("rated"), "speed": ch.get("speed"),
                "initialFen": ch.get("initialFen"),
                "timeControl": ch.get("timeControl"),
                "auto_accepted": accepted,
            }))
            if accepted:
                continue  # keep streaming: gameStart should follow
            return
        if typ == "gameStart":
            g = ev.get("game", {})
            print("LICHESS_EVENT " + json.dumps({"type": "gameStart", "gameId": g.get("id"),
                                                 "opponent": g.get("opponent")}))
            return
        if typ == "gameFinish":
            print("LICHESS_EVENT " + json.dumps({"type": "gameFinish", "gameId": (ev.get("game") or {}).get("id")}))
    print("LICHESS_TIMEOUT events", round(time.time() - t0, 1))


def snapshot(gid, state=None, full=None):
    st = state or (full or {}).get("state") or {}
    return {
        "gameId": gid,
        "status": st.get("status"),
        "moves": (st.get("moves") or "").split(),
        "wtime": st.get("wtime"), "btime": st.get("btime"),
        "winc": st.get("winc"), "binc": st.get("binc"),
        "winner": st.get("winner"),
        "white": ((full or {}).get("white") or {}).get("name"),
        "black": ((full or {}).get("black") or {}).get("name"),
        "initialFen": (full or {}).get("initialFen"),
        "clock": (full or {}).get("clock"),
        "rated": (full or {}).get("rated"),
        "speed": (full or {}).get("speed"),
    }


def cmd_show(a):
    for ev in stream_lines(f"/api/bot/game/stream/{a.gameId}", 20):
        if ev.get("type") == "gameFull":
            print(json.dumps(snapshot(a.gameId, full=ev), indent=1))
            return
        if ev.get("type") == "gameState":
            print(json.dumps(snapshot(a.gameId, state=ev), indent=1))
            return


def cmd_stream(a):
    seen = 0
    full = None
    t0 = time.time()
    for ev in stream_lines(f"/api/bot/game/stream/{a.gameId}", a.timeout):
        typ = ev.get("type")
        if typ == "gameFull":
            full = ev
            st = ev.get("state") or {}
            n = len((st.get("moves") or "").split())
            if n > a.after:
                print("LICHESS_EVENT " + json.dumps(snapshot(a.gameId, full=full)))
                return
            seen = n
        elif typ == "gameState":
            st = ev
            n = len((st.get("moves") or "").split())
            if n > a.after:
                print("LICHESS_EVENT " + json.dumps(snapshot(a.gameId, state=st, full=full)))
                return
            if st.get("status") not in (None, "started"):
                print("LICHESS_EVENT " + json.dumps(snapshot(a.gameId, state=st, full=full)))
                return
            seen = n
        elif typ in ("chatLine", "opponentGone"):
            continue
    print("LICHESS_TIMEOUT stream", a.gameId, "after", a.after, round(time.time() - t0, 1))


def cmd_move(a):
    code, txt = api("POST", f"/api/bot/game/{a.gameId}/move/{a.uci}",
                    data={"offeringDraw": "true"} if a.draw else None,
                    form=True)
    print(code, txt[:300])


def cmd_chat(a):
    print(jcall("POST", f"/api/bot/game/{a.gameId}/chat",
                {"room": a.room, "text": a.text}, form=True))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("whoami")
    sub.add_parser("upgrade")
    p = sub.add_parser("challenge")
    p.add_argument("opponent")
    p.add_argument("--fen")
    p.add_argument("--limit", type=int, default=600)
    p.add_argument("--inc", type=int, default=0)
    p.add_argument("--color", default="random")
    p.add_argument("--rated", action="store_true")
    p = sub.add_parser("accept")
    p.add_argument("challengeId")
    p = sub.add_parser("events")
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--auto-accept", action="store_true")
    p.add_argument("--only", default=None, help="only auto-accept from this username")
    p = sub.add_parser("stream")
    p.add_argument("gameId")
    p.add_argument("--after", type=int, default=-1)
    p.add_argument("--timeout", type=int, default=3600)
    p = sub.add_parser("show")
    p.add_argument("gameId")
    p = sub.add_parser("move")
    p.add_argument("gameId")
    p.add_argument("uci")
    p.add_argument("--draw", action="store_true")
    p = sub.add_parser("chat")
    p.add_argument("gameId")
    p.add_argument("text")
    p.add_argument("--room", default="player")
    a = ap.parse_args()
    {"whoami": cmd_whoami, "upgrade": cmd_upgrade, "challenge": cmd_challenge,
     "accept": cmd_accept, "events": cmd_events, "stream": cmd_stream,
     "show": cmd_show, "move": cmd_move, "chat": cmd_chat}[a.cmd](a)


if __name__ == "__main__":
    main()
