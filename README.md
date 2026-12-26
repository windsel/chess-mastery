# chess-mastery — a Hermes chess teacher skill

<p align="center">
  <img src="thumbnail.png" alt="Chess Skill — Hermes Personal Chess Teacher" width="760">
</p>

Turns your Hermes into a chess teacher with **18 books** behind it, distilled so the skill
works without any of the PDFs: 8 learning books (Rozman, Capablanca, Euwe, Chernev, Seirawan
×2, Silman, Stean) and the classics (Alekhine, Tal, Nezhmetdinov, Fischer), with Stockfish as
the referee. Every lesson card cites its sources on three lines (`Source`, `Euwe`, `More`),
and the two model-game strands — Euwe's 25 games and Chernev's 33 — ship as PGNs.

## What it does

- **Your profile** — imports your chess.com games (public API, no login), screens the whole
  archive with Stockfish, deep-analyses the instructive ones, and writes up your accuracy
  by phase, your real openings, conversion rate, blunder patterns, time usage.
- **One lesson per chat** — a two-position retrieval warm-up, concept first, worked
  examples (one from Euwe's model games, guess-the-move), then 6–8 positions of the same
  theme (2–4 moves deep), a teach-back and a debrief. Progress is tracked in the skill. Every
  practice position goes into a deck (`deck.py`) and comes back as a retrieval warm-up at
  1/3/7/21 days. The course is the same fundamentals sequence for everyone — the profile
  changes the emphasis and the pace, not the spine, and a lesson is never a quiz of your own
  blunders.
- **A learning guide, not a timetable** — `98-study-plan.md` is how the teaching works: the
  lesson loop (retrieval warm-up → concept → examples → practice → teach-back), spaced review
  (1/3/7/21/45/90 days, a real position deck with `deck.py due` / `result` / `stats`), how the
  teacher uses each book, what to check when the student asks how they are doing, and the
  play rules. **No timeline, no deadlines** — a pace is offered only if the student asks for
  one.
- **Library audit** — `99-library-gaps.md` says what the 18 books cover, which instruction
  books are still missing for a ~1100–1300 club player and in what order to buy them.
- **Practice + studies** — every lesson comes with an official Lichess Practice link where
  one exists, or 6–8 themed Lichess puzzles or vetted public studies; interactive gamebook
  studies can be built on the spot.
- **Live classroom** — you play on a real Lichess board (bot API), Hermes replies and
  comments on your moves, or gives you interactive Lichess study lessons (gamebook mode).
- **Book knowledge** — digests of 18 books (Rozman, Capablanca, Euwe, Chernev, Seirawan ×2,
  Silman, Stean, Alekhine ×4, Nezhmetdinov ×2, Tal ×2, Fischer, Russians vs Fischer) with an
  engine-verification convention: wherever old theory is doubtful it's marked
  `(verify: engine)`, and Stockfish is the referee, not Hermes' memory. Each digest is
  standalone: the rules, quotes and examples are in the file; page numbers are provenance.

## Setup (once) — or just ask Hermes

```bash
hermes skills install windsel/chess-mastery/chess-mastery
# or: hermes skills install https://raw.githubusercontent.com/windsel/chess-mastery/main/chess-mastery/SKILL.md
```

- `pip install chess` + install Stockfish 17–19 (`STOCKFISH=/path/to/stockfish`)
- Optional, for live play: a Lichess bot account + a token (`bot:play`, `study:write`)
  saved at `~/.hermes/chess/lichess_token.txt`

Then just say: **"build my chess profile from chess.com — username X"**

## What's inside

```
chess-mastery/
  SKILL.md                      the skill: setup, procedures, pitfalls
  references/
    01-rozman-how-to-win.md     book notes (18 books, each standalone)
    02-capablanca-fundamentals.md
    03..07 Alekhine · 06,10 Nezhmetdinov · 08,09 Tal · 11 Euwe · 12 Fischer · 13 Russians vs Fischer
    14-logical-chess.md         Chernev, Logical Chess: Move by Move
    15-winning-chess-tactics.md Seirawan & Silman, Winning Chess Tactics
    16-silman-complete-endgame-course.md   Silman, Complete Endgame Course (by rating band)
    17-winning-chess-strategies.md Seirawan & Silman, Winning Chess Strategies
    18-simple-chess.md          Stean, Simple Chess
    games/                      PGNs: Euwe G1–G25, Logical Chess #01–#33
    90-teaching-playbook.md     how to teach: lesson format, behaviour rules
    91-engine-checks.md         Stockfish recipe + (verify: engine) convention
    92-glossary.md              chess terms
    93-player-profile.md        player profile template (fill from the pipeline)
    94-rapid-analysis-pipeline.md   screen → select → deep → profile
    95-live-classroom.md        Lichess bot API + gamebook studies
    96-curriculum.md            a 36-lesson curriculum template (all 8 learning books cited)
    97-progress.md              progress tracker template (lessons, review queue, strands, benchmarks)
    98-study-plan.md            the learning guide template (loop, retrieval, no timeline)
    99-library-gaps.md          what the library covers, what's missing, what to buy next
    deck.json                   the position deck / review queue (starts empty)
  scripts/
    analyze_game.py             single-game review (accuracy + ranked blunders)
    deck.py                     spaced-repetition deck CLI (add/import-puzzles/due/result/list/stats)
    lichess_bridge.py           Lichess bot CLI (whoami/upgrade/challenge/events/stream/move/chat)
    study_tools.py              Lichess study CLI (create/import/export/chapters)
    book_text.py                optional: extract a book PDF you own to text (text layer or OCR)
    profile/                    batch profiling pipeline (screen, select, deep, aggregate, stats, moments)
```

## Quick start (things to say)

- **"Build my chess profile from my chess.com games — username X"** → imports the archive,
  runs the pipeline (`94`), writes the profile.
- **"Start lesson 1"** / **"next lesson"** / **"where am I in the course"** → a lesson chat
  from `96-curriculum.md` + `97-progress.md`.
- **"What should I study"** / **"how do I get better"** → the learning guide in `98` (no timeline;
  a pace is offered only if you ask).
- **"Which chess books should I get"** → `99-library-gaps.md`.
- **"Analyse this game"** / **"why was my move bad"** → single-game review.
- **"Play me live on Lichess"** / **"make me a study lesson on the fork"** → `95`.

## Notes

- No personal data, no accounts, no tokens in the skill. Your games, profile and progress
  files stay in your own `~/.hermes/chess/`.
- Book notes are summaries/teaching digests, not the books themselves.
- Stockfish is the referee: book claims marked `(verify: engine)` should be checked with the
  engine before being repeated as fact.
- Works for beginners through ~1500; the book notes tell you what to add when you're higher
  rated. Feedback and PRs welcome.
