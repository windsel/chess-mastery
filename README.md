# Chess Mastery — a Hermes skill (shareable)

<p align="center">
  <img src="thumbnail.png" alt="Chess Skill — Hermes Personal Chess Teacher" width="760">
</p>

A chess teacher skill for Hermes Agent. From the Discord post:

> hermes becomes your teacher, analyze your games to create a personalized profile of you
> and your play, create curriculum and lessons for you (adapting to your level), from
> multiple chess books (capablanca, levy rozman, alekhine, fischer, tal, must read books
> for beginners / intermediate), you can add more books if you're higher rated, link with
> lichess for live classrooms / games against your hermes, import your games from
> chess.com, use stockfish 19 for verification (trust stockfish above hermes reasoning,
> verify lines from the books if needed)

## What's inside

```
chess-mastery/
  SKILL.md                      the skill: what it does, setup, procedures, pitfalls
  references/
    01-rozman-how-to-win.md     book notes (13 books)
    02-capablanca-fundamentals.md
    03..07 Alekhine · 06,10 Nezhmetdinov · 08,09 Tal · 11 Euwe · 12 Fischer · 13 Russians vs Fischer
    90-teaching-playbook.md     how to teach: lesson format, behaviour rules
    91-engine-checks.md         Stockfish recipe + (verify: engine) convention
    92-glossary.md              chess terms
    93-player-profile-template.md
    94-rapid-analysis-pipeline.md   screen → select → deep → profile
    95-live-classroom.md        Lichess bot API + gamebook studies
    96-curriculum.md            a 36-lesson curriculum template to adapt to the player (Rozman + Capablanca)
    97-progress.md              progress tracker template
  scripts/
    analyze_game.py             single-game review (accuracy + ranked blunders)
    lichess_bridge.py           Lichess bot CLI (whoami/upgrade/challenge/events/stream/move/chat)
    study_tools.py              Lichess study CLI (create/import/export/chapters)
    profile/                    batch profiling pipeline (screen, select, deep, aggregate, stats, moments)
```

## Install

**With Hermes (one line):**

```bash
hermes skills install https://raw.githubusercontent.com/windsel/chess-mastery/main/chess-mastery/SKILL.md
# or
hermes skills install windsel/chess-mastery/chess-mastery
```

**Or manually:**

1. Copy the `chess-mastery` folder into your Hermes skills directory, e.g.
   `~/.hermes/skills/chess/chess-mastery/` (or
   `~/.hermes/profiles/<your-profile>/skills/chess/chess-mastery/`).
2. Install the prerequisites: **Stockfish** (17–19 — e.g. `~/.local/bin/stockfish`) and
   **python-chess** (`pip install chess`, python 3.10+).
3. Set `STOCKFISH=/path/to/stockfish` if it is not `stockfish` on your PATH.
4. (Optional) For live play: create a **Lichess bot account + API token** with
   `bot:play` and `study:write`, save the token in `~/.hermes/chess/lichess_token.txt`
   (chmod 600). See `references/95-live-classroom.md`.
5. Start a new chat and ask.

## Quick start (things to say)

- **"Build my chess profile from my chess.com games — username X"** → imports the archive,
  runs the pipeline (`94`), writes the profile.
- **"Start lesson 1"** / **"next lesson"** / **"where am I in the course"** → a lesson chat
  from `96-curriculum.md` + `97-progress.md`.
- **"Analyse this game"** / **"why was my move bad"** → single-game review.
- **"Play me live on Lichess"** / **"make me a study lesson on the fork"** → `95`.

## Notes

- The skill is agnostic: no personal data, no accounts, no tokens. Your games, profile and
  progress files stay in your own `~/.hermes/chess/` and your skill copy.
- Book notes are summaries/teaching digests, not the books themselves.
- Stockfish is the referee: book claims marked `(verify: engine)` should be checked with the
  engine before being repeated as fact.
