# 95 — Live classroom: playing positions and games on Lichess

How the interactive lessons work: the student plays on a real Lichess board, their move
reaches the agent instantly, the agent answers with a move + a teacher note. A Lichess
**study in `gamebook` mode** covers drills (instant right/wrong feedback, no clocks); a
clocked challenge game is for play-outs (conversion, defending).

## 1. Platform decision

| Platform | Can the agent play the student live? | Verdict |
|---|---|---|
| chess.com | **No play API** (PubAPI is read-only: profile/games/puzzle stats); "Classroom" is for human coaches | dead end for live play |
| **Lichess Board/Bot API** | **Yes** — games, moves, chat, clock, challenges **from any FEN** | ✅ first choice |
| Lichess Studies / analysis / practice | static lessons, comments, puzzles | homework / drills |
| lichess-bot (GitHub) | bridge to a UCI engine — shows the architecture | reference only |
| AI-coach apps | closed products, not wired to Hermes | no |

**Rule: check for an existing play API before writing any board UI.** (A local
`server.py + board.html` was prototyped once; Lichess was the right answer and the local
UI was deleted.)

## 2. Lichess bot setup (once)

1. Create a **fresh throwaway account** on lichess.org (a computer that plays must be a
   bot account; **the bot flag is irreversible** — never upgrade the personal account).
2. Create a personal API token at `lichess.org/account/oauth/token/create` with scopes
   **`bot:play`** and **`study:write`** (+ `challenge:write`, optional). Save the token
   into `~/.hermes/chess/lichess_token.txt` (chmod 600) or `$LICHESS_TOKEN`. Never put a
   token in the skill or a note.
3. The agent: `lichess_bridge.py upgrade` → `POST /api/bot/account/upgrade` (once; marks
   the account BOT; `whoami` should then show `title: BOT`).
4. The **student** needs their own normal (non-bot) Lichess account to play from.

### Endpoints (form-encoded bodies, `Authorization: Bearer <token>`)

```
POST /api/bot/account/upgrade                flag the account as a bot (irreversible)
GET  /api/account                            whoami → title == "BOT" after upgrade
GET  /api/account/playing                    active games (the only working status check)
GET  /api/stream/event                       NDJSON: incoming challenges, gameStart, gameFinish
POST /api/challenge/{username}               FORM: rated=false & clock.limit=900 &
     clock.increment=10 & color=black & variant=standard & fen=<FEN>
POST /api/challenge/{challengeId}/accept     accept an incoming challenge
GET  /api/bot/game/stream/{gameId}           NDJSON: gameFull → gameState (moves list)
POST /api/bot/game/{gameId}/move/{uci}       the teacher's move
POST /api/bot/game/{gameId}/chat             FORM: room=player & text=...
POST /api/bot/game/{gameId}/resign | /abort  end it
POST /api/study + /api/study/{id}/import-pgn studies — see §7
```

- The challenge body is **form-encoded** (`clock.limit`, `clock.increment`, `color`,
  `variant`, `fen`), not nested JSON; `variant` stays `standard` — the `fen` field turns it
  into a from-position game (`variant.key: fromPosition` in the reply).
- `color` = the **challenger's** (bot's) colour: set it opposite to the side to move in
  `fen` so the student moves first.
- `clock.limit` in seconds (900 = 15 min), `clock.increment` in seconds; `fen` is
  standard-chess only.
- Only one global `/api/stream/event` per token at a time — kill any old watcher before
  starting a new stream, or the new stream receives nothing. The bot is "online for
  challenges" only while its stream is open: open the stream **before** creating a
  challenge.
- The event stream also echoes **our own outgoing** challenge
  (`challenge.challenger.name == our username`) — skip those events or the watcher exits
  spuriously. After accepting an incoming challenge, keep reading until `gameStart`
  (gameId == challengeId).
- `GET /api/challenge/{id}` → 404 (no status endpoint); use `/api/account/playing` to check
  whether a game actually started.
- Regular accounts use `/api/board/*` with scope `board:play`; bot accounts use `/api/bot/*`
  with `bot:play`.

### Challenge expiry — the trap that costs an hour

Lichess sweeps unseen real-time challenges every 10 s and marks any created > 20 s ago
"offline": a **bot→human challenge vanishes from the human's notification** unless they
take it almost instantly. "I sent the challenge, accept it when you see it" fails.

Working patterns:
1. **The student challenges the bot; the bot auto-accepts** (preferred — no timing race).
   Run the event watcher with auto-accept restricted to their username and let it keep
   streaming to `gameStart`:
   `python3 scripts/lichess_bridge.py events --auto-accept --only <student> --timeout 7200`
   → on a challenge event it POSTs `/api/challenge/{id}/accept`, prints `LICHESS_ACCEPT`,
   stays connected; prints one `LICHESS_EVENT {...}` on `gameStart` and exits (→ wakes the
   agent). For a position exercise give the analysis link
   `https://lichess.org/analysis/fromPosition/<FEN, spaces → _>` → "Play with a friend" /
   "Continue from here" → opponent `<bot>`. Normal game: `lichess.org/@/<bot>` →
   Challenge → 15+10 casual.
2. Or the agent creates the challenge only when the student is sitting at the board and
   accepts from the bell within seconds.

## 3. The live bridge loop

1. A small background watcher blocks until the student's move arrives and then exits,
   printing one line. Launch it with `terminal(background=True, notify=True)` — the exit
   wakes the agent mid-session (`lichess_bridge.py stream <gameId> --after N`).
2. On wake: read the move, run Stockfish at **depth 12–16** on the position before/after
   (win% formula in `94-rapid-analysis-pipeline.md`), classify by win%-loss:
   inaccuracy ≥ 5, mistake ≥ 10, blunder ≥ 25.
3. Write the teacher note in chat: what the move did, the idea behind it, the better move
   (and why) — one short paragraph, no engine line dump. Optionally mirror a short version
   into the game chat.
4. Post the reply move, then immediately start the next watcher before ending the turn.
5. For an exercise: if the move was not the best, say so and let them take it back or try
   again; only advance when they find the idea.

## 4. The bridge script — `scripts/lichess_bridge.py`

Token: `$LICHESS_TOKEN` or `~/.hermes/chess/lichess_token.txt` (first line).

| command | what it does |
|---|---|
| `whoami` | GET /api/account (expect `title: BOT` after upgrade) |
| `upgrade` | POST /api/bot/account/upgrade (once, irreversible) |
| `challenge <user> --fen F --limit 900 --inc 10 --color black` | create a challenge |
| `accept <challengeId>` | accept an incoming challenge |
| `events [--auto-accept --only USER] [--timeout N]` | follow /api/stream/event; prints `LICHESS_EVENT {...}` and exits on a challenge (unless auto-accepted) or `gameStart` |
| `stream <gameId> --after N [--timeout N]` | follow one game; exits when the move count > N or the game ends → `LICHESS_EVENT` carries the full `moves` list (UCI) + `status`, clocks |
| `move <gameId> <uci>` · `chat <gameId> "text"` · `show <gameId>` | teacher move · chat line · one snapshot |

Live loop: run the watcher with `terminal(background=True, notify=True)`; its exit wakes
the agent. On wake: read the event JSON (moves list → replay with python-chess), eval
before/after at depth 12–16, reply in chat (optionally also `chat`), `move`, then re-arm
`stream --after <len(moves)>` before ending the turn.

## 5. Mining exercise positions from the student's own games

**Rule (Dec 2026): these are never the lesson.** A position from the student's games may only
be the last one or two reps of a themed set whose concept was taught first (`98` §8). "Find
the best move here — you blundered in this game" teaches nothing; a themed set of 6–8
positions does. Use the selection rules below to supply those spare reps, not to build a
quiz.

From `analysis/deep*/<uuid>.json` (+ PGN replay to get the FEN): per ply there are
`is_me`, `label`, `loss`, `cp_before`, `best` (SAN), `phase`, `clk`.

| Lesson type | Selection rule |
|---|---|
| **"What did his last move threaten?"** | the student's ply `is_me`, label blunder, 250 ≤ loss ≤ 1500, `phase == middlegame`, move 8–45, abs(cp_before) ≤ 600, previous (opponent) SAN has no `x`/`+` |
| **Reset after opponent blunder** | previous ply is opponent's blunder (250–1500), the student's reply lost ≥ 80 while they were +150 |
| **Conversion** | game reached +3 (max ucp ≥ 300) and outcome ≠ W, the student's move lost ≥ 250 with eval ≥ +200 |

- Avoid mate-score blowouts (loss ≥ 2000 or cp_before > 600) — not instructive at ~1100.
- A throwaway python script over `analysis/deep*/` printing candidates with their FEN is
  enough — nothing to install or keep.

## 6. Lesson design (see also 96/97)

- **The lesson plan is `96-curriculum.md`** (36 lessons, 5 phases, from all eight learning
  books — Rozman, Capablanca, Euwe + Chernev, Seirawan ×2, Silman, Stean) with progress in
  `97-progress.md` and the learning guide in `98-study-plan.md` (no timeline); a lesson chat
  picks ONE lesson from there.
- Lesson shape: warm-up (2 positions from `deck.py due`) → concept (3–5 min, ask first) →
  2–3 worked examples (one from the card's Euwe line, guess-the-move) → 6–8 positions ALL of
  that one theme (2–4 moves deep, easiest first, added to the deck) → teach-back → debrief in
  `97-progress.md`, the deck sets the review dates.
- **Preferred delivery for drills: a Lichess study in `gamebook` mode (§7)** — instant
  right/wrong feedback, retry built in, no clocks.
- Rejected: a quiz of five unrelated "find the best move" positions from blunders, one
  move each, with no idea taught first.
- On every wrong move: name it, the idea, why, the better move — one short paragraph.
- A blunder in a live game gets the same treatment: name it, explain the idea, show the
  better move, offer to rewind.

## 7. Studies — interactive lessons (gamebook)

Lichess studies have a `gamebook` chapter mode = interactive lesson: the viewer must play
the mainline moves; a comment on a wrong-move branch is shown as the specific error message
for that move; comments on mainline nodes are the instructions shown before the move; a
node-level `hint` (editable in the UI only) enables a "Get a hint" button.

API (scope **`study:write`**):

```
POST /api/study            FORM: name, visibility=unlisted, computer=nobody,
                           explorer=nobody, cloneable=owner, shareable=everyone,
                           chat=nobody, sticky=true → {"id": studyId}
POST /api/study/{id}/import-pgn
                           FORM: pgn=<PGN text>, mode=gamebook
DELETE /api/study/{id}/{chapterId}     remove a chapter
GET  /api/study/{id}.pgn               export (list chapter ids, verify)
```

- Study visibility enum for computer/explorer/cloneable/shareable/chat is
  `nobody|owner|contributor|member|everyone`.
- A new study is born with one empty "Chapter 1" — delete it after importing the real
  chapters (ids via `export`).
- `mode` enum: `practice` (play vs computer), `conceal` (hide next moves), `gamebook`
  (interactive lesson). Pass `mode=gamebook`.
- One PGN per chapter; several games separated by blank lines → several chapters (≤ 64).
- Per-chapter PGN headers: `[ChapterName "..."]`, `[FEN "..."]` + `[SetUp "1"]`, and
  `[Orientation "white"|"black"]` — **the Orientation tag works on import** (no need for the
  `orientation` form param when chapters differ).
- PGN comment semantics: comment on the **root node** (before move 1) = the instruction;
  mainline = the correct line, comment on a mainline node = feedback after that move; a
  **variation with a comment on its first move** = error message if that wrong move is played.
- Hint (`gamebook.hint`) and general deviation message are NOT settable through PGN import.
- python-chess 2.1: `node.comments` is a LIST — `node.comments.append("text")`;
  `node.comment = "..."` silently does nothing. Export with
  `game.accept(chess.pgn.StringExporter(headers=True, variations=True, comments=True))`
  (`str(game)` drops comments).
- `GET /api/study/{id}.pgn` can lag a few seconds behind an import.
- Import order = chapter order; chapters cannot be reordered via API (delete + re-import).
  A repeated import duplicates every chapter — clean duplicates with DELETE.
- Multi-move exercises: mainline = the whole solution line (their move, forced reply, their
  next move…). `GET /api/puzzle/next?angle=<theme>&difficulty=easier` (auth: `puzzle:read` or
  any token) returns `fen` + `solution` (UCI list) + `rating` + `themes` — random and
  repeats itself if called many times.
- Helper CLI `scripts/study_tools.py`: `create "name"`, `import <study> file.pgn --mode
  gamebook`, `export <study> [--out f.pgn]`, `chapters <study>`.

## 8. Pitfalls

- **Bot flag is irreversible** — brand-new Lichess account, never the personal one.
- **A bot→human challenge dies after ~20 s unseen** — never rely on the student accepting a
  challenge you send; have THEM challenge the bot and auto-accept it in the event watcher.
- **One global `/api/stream/event` per token** — kill the old watcher before starting a new
  stream.
- **Open the event stream before creating a challenge** — a challenge created while the
  bot has no open stream vanishes.
- **Never use a puzzle-rating gap as a diagnosis** — puzzle ratings normally sit well above
  rapid ratings.
- **No "fix list" answers** — turn each diagnosis into a position played live with feedback.
- Run scripts with the python that has python-chess (e.g. `/usr/bin/python3` on some
  systems, a venv on others).
- `fen` challenges are standard chess only; don't send Chess960/odds.
- Verify a `best_uci` against its FEN before using it: `chess.Board(fen).parse_san(best)`.
- **Cloudflare blocks headless browsers on lichess.org** — verify pages via the API instead.


## 9. Public Lichess studies — finding, vetting, using

Other people's public studies are free lesson material: real annotations, chapter names,
gamebook drills. But they are user content — anyone can publish an error. Use them only
after vetting, and pick by the student's lesson/level, not by what looks nice.

### Find
- `web_search("site:lichess.org/study fork tactics beginner")` → study URL + title.
- Official Lichess account: `python3 scripts/study_tools.py byuser lichess` → 460 studies
  (championship annotations, puzzle packs, model games).
- Study URL form: `lichess.org/study/<id>` (or `/study/<id>/<chapterId>`).
- `lichess.org/study/search?q=` is Cloudflare-blocked for headless browsers — don't fight
  it, use web search.

### Fetch (no token needed)
- `python3 scripts/study_tools.py fetch <id> --out study.pgn` or GET
  `https://lichess.org/api/study/<id>.pgn`.
- Chapters carry `[ChapterName]`, `[StudyName]`, `[Annotator]` (the author), `[FEN]` when
  the start position is set, comments as PGN comments, and variations (the wrong-move
  branches of a gamebook).

### Vet before giving it to a student (mandatory)
- **Engine check:** `python3 scripts/verify_study.py <id> --depth 14` (or a saved .pgn).
  It replays each chapter's mainline with Stockfish and prints the worst move per chapter
  as a cp loss (mover POV): `ok` < 100, `warn` 100–250, `BAD` >= 250.
- Then read, because the engine cannot judge level fit:
  1. **Theme + level** — read the title and the first comments. "Beginner"/"Intro" fits a
     ~1000 player; "advanced"/"master" does not. Compare with the profile (rating, leaks,
     openings). A study can be correct and still be too hard or too easy — skip it.
  2. **Flagged moves** — a `BAD` move is fine only when the chapter comment says the move
     is deliberately bad ("why does Nf6 fail?"). Otherwise don't use that chapter.
  3. **Claims** — "mate in 2", "wins the bishop": verify on the board/engine. Studies
     miscount often.
  4. **Validity** — FEN parses, side to move matches the text, `[Variant "Standard"]`.
  5. **Language + length** — comments in a language the student reads (else use only the
     positions); <= about 8–10 chapters per lesson, otherwise pick chapters by name.
  6. **Still public** — `fetch` works with no token; note the URL.

### Use
- Homework: link the study (or the chapter URL) next to the lesson card and say which
  chapters to do.
- Or copy chapters into the student's own study: `study_tools.py import <ownStudy>
  selected.pgn --mode gamebook` — add a comment crediting the author + URL.
- Always credit: "study by <author>: <url>".
- If it fails a check, skip it. Fallbacks: `/api/puzzle/next?angle=<theme>` (themed), or a
  position from the student's own games as a spare rep at the end of that themed set
  (`98` §8).


### Official Lichess Practice — interactive lessons to assign directly

https://lichess.org/practice — Lichess's own 32 interactive lessons in 5 groups: Checkmates
(7), Fundamental tactics (8), Advanced tactics (10), Pawn endgames (3), Rook endgames (4).
Each is a guided gamebook with hints and retries; official, so no vetting needed — just
match the level.

- Per-lesson deep links are in `96-curriculum.md` ("**Lichess practice**" lines).
- Deep-link form: `https://lichess.org/practice/<group>/<slug>/<chapterId>` (the chapter id
  is also a study id: `https://lichess.org/api/study/<id>.pgn` works).
- For a stronger player skip the basic ones (Piece Checkmates I, Checkmate Patterns I) and
  use Checkmate Patterns III–IV, Intermediate/Practical Rook Endings and Advanced tactics.
- Use as homework or as the practice phase of the lesson (then ask what they saw).
