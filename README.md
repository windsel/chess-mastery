# chess-mastery — a Hermes chess teacher skill

<p align="center">
  <img src="thumbnail.png" alt="Chess Skill — Hermes Personal Chess Teacher" width="760">
</p>

Turns your Hermes into a chess teacher with 13 books behind it (Capablanca, Rozman,
Alekhine, Nezhmetdinov, Tal, Euwe, Fischer) and Stockfish as the referee. The books give
the ideas, the engine decides if they still hold. All three instruction books — Rozman,
Capablanca and Euwe — are cited in every lesson.

## What it does

- **Your profile** — imports your chess.com games (public API, no login), screens the whole
  archive with Stockfish, deep-analyses the instructive ones, and writes up your accuracy
  by phase, your real openings, conversion rate, blunder patterns, time usage.
- **One lesson per chat** — a two-position retrieval warm-up, concept first, worked
  examples (one from Euwe's model games, guess-the-move), then 6–8 positions of the same
  theme (2–4 moves deep), a teach-back and a debrief. Progress is tracked in the skill. The
  lesson plan is built from your profile, so a 900 player and a 1600 player don't get the
  same lessons.
- **A study plan, not just lessons** — `98-study-plan.md` turns the 36 lessons into 12 weeks
  of work: three sessions a week, one 15+10 game and review, 10–15 puzzles a day, one Euwe
  model game a week, a reading track, spaced retrieval (1/3/7/21 days) and checkpoints at
  weeks 4, 8 and 12.
- **Library audit** — `99-library-gaps.md` says what the 13 books cover, which instruction
  books are missing for a ~1100–1300 club player and in what order to buy them.
- **Practice + studies** — every lesson comes with an official Lichess Practice link where
  one exists, or 6–8 positions built from your games, themed Lichess puzzles or vetted
  public studies; interactive gamebook studies can be built on the spot.
- **Live classroom** — you play on a real Lichess board (bot API), Hermes replies and
  comments on your moves, or gives you interactive Lichess study lessons (gamebook mode).
- **Book knowledge** — digests of 13 books (Rozman, Capablanca, Alekhine ×3, Nezhmetdinov
  ×2, Tal ×2, Euwe, Fischer) with an engine-verification convention: wherever old theory is
  doubtful it's marked `(verify: engine)`, and Stockfish is the referee, not Hermes' memory.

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
    01-rozman-how-to-win.md     book notes (13 books)
    02-capablanca-fundamentals.md
    03..07 Alekhine · 06,10 Nezhmetdinov · 08,09 Tal · 11 Euwe · 12 Fischer · 13 Russians vs Fischer
    90-teaching-playbook.md     how to teach: lesson format, behaviour rules
    91-engine-checks.md         Stockfish recipe + (verify: engine) convention
    92-glossary.md              chess terms
    93-player-profile.md        player profile template (fill from the pipeline)
    94-rapid-analysis-pipeline.md   screen → select → deep → profile
    95-live-classroom.md        Lichess bot API + gamebook studies
    96-curriculum.md            a 36-lesson curriculum template (Rozman + Capablanca + Euwe)
    97-progress.md              progress tracker template (lessons, plan, review queue, strand)
    98-study-plan.md            12-week study plan template (rhythm, reading, retrieval, checkpoints)
    99-library-gaps.md          what the library covers, what's missing, what to buy next
  scripts/
    analyze_game.py             single-game review (accuracy + ranked blunders)
    lichess_bridge.py           Lichess bot CLI (whoami/upgrade/challenge/events/stream/move/chat)
    study_tools.py              Lichess study CLI (create/import/export/chapters)
    profile/                    batch profiling pipeline (screen, select, deep, aggregate, stats, moments)
```

## Quick start (things to say)

- **"Build my chess profile from my chess.com games — username X"** → imports the archive,
  runs the pipeline (`94`), writes the profile.
- **"Start lesson 1"** / **"next lesson"** / **"where am I in the course"** → a lesson chat
  from `96-curriculum.md` + `97-progress.md`.
- **"Make me a study plan"** / **"what should I study"** → the 12-week plan in `98`.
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
