---
name: chess-mastery
description: "Teach chess from books with Stockfish: profile, lessons."
version: 0.6.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Chess, Coaching, Analysis, Stockfish, Books]
---

# Chess Mastery — books + Stockfish

A chess teaching knowledge base distilled from an 18-book library — learning books (Rozman,
Capablanca, Euwe, Chernev, Seirawan ×2, Silman, Stean) and classics (Tal, Alekhine,
Nezhmetdinov, Fischer) — with **Stockfish** checking the places where old theory is wrong. It:

- answers chess questions from the books (opening, middlegame, endgame, classics)
- imports your games (chess.com public API / Lichess), builds a personal player profile
  from engine analysis of your whole archive
- builds your lesson plan from those books — **every learning book appears in the lessons**
  (each card cites `Source`, `Euwe`, `More`) — adapted to your level from the profile (a
  36-lesson starter template is included; its order is fixed and the profile tunes the
  emphasis), with a learning guide
  in `98` (no timeline — the student sets the pace)
- teaches live: interactive Lichess study lessons (gamebook) and real games against the
  coach through the Lichess Bot API.

The library covers the three instruction books plus ten classics; `99-library-gaps.md` is the
audit of what is missing and what to buy next.

## When to Use

- "analyse my game", "why was my move bad", "what should I have played"
- "lesson 3", "next lesson", "where am I in the course", "teach me"
- "what should I study", "study plan", "make me a plan" → `98-study-plan.md` + `97-progress.md`
- "which chess books should I get" → `99-library-gaps.md`
- "how do I improve at chess", "explain this tactic", "what's the plan in this position"
- opening, middlegame or endgame questions; "what would Tal/… play here"
- studying a classic attacker: Tal, Alekhine, Nezhmetdinov, Fischer, Capablanca
- live board / Lichess study / challenge work → `95-live-classroom.md`

## Setup (once)

- **Stockfish** — install Stockfish (17–19) e.g. at `~/.local/bin/stockfish`; set
  `STOCKFISH=/path/to/stockfish` (scripts fall back to `stockfish` on PATH).
- **python-chess 2.x** — `pip install chess` with the python you will run scripts with.
- **Position deck / review queue** — `references/deck.json`, driven by `scripts/deck.py`
  (`due` · `result` · `add` · `import-puzzles` · `list` · `stats`; intervals 1/3/7/21/45/90
  days). Every lesson's practice positions live here and come back as warm-up on their due
  date — open every lesson chat with `deck.py due`.
- **Working folder** `~/.hermes/chess/` (override with `CHESS_HOME`):
  `data/games-YYYY-MM.json`, `analysis/` (pipeline output), `lessons/` (PGN builders),
  `lichess_token.txt` (chmod 600, optional — for live play and studies).
- **Optional — Lichess bot account + token** (scopes `bot:play` + `study:write`) for live
  play and interactive lessons; see `references/95-live-classroom.md`.
- **Self-contained — no book files are shipped or needed.** The `references/NN-*.md` files are
  the distilled content (rules, quotes with page refs, model games, drills, caveats): every
  lesson card and procedure reads from them, not from a PDF. Practice positions come from
  Lichess Practice / puzzles / studies, or a spare rep from the student's own games at the
  end of a themed set (`98` §8). A page ref points at the
  printed book if the user owns one; nothing breaks without it.
- **Books are the teacher's material** — the student is never assigned reading (they may read
  a book if they want to). If a user does own a PDF, `scripts/book_text.py <pdf> <out> [--ocr]`
  extracts it (text layer or OCR) for an exact quote or diagram.
- Reference files are loaded on demand — `skill_view(name="chess-mastery", file_path="references/<file>.md")`.

## First run — build the player profile

1. **Import games** — chess.com public API (no login, needs a browser-like User-Agent):
   `GET https://api.chess.com/pub/player/<username>/games/archives` → list of monthly
   archive URLs → download each month into `~/.hermes/chess/data/games-YYYY-MM.json`.
   (Lichess: `https://lichess.org/api/games/user/<username>` — convert to the same layout.)
2. **Profile pipeline** — `references/94-rapid-analysis-pipeline.md` with `scripts/profile/`:
   `screen.py` (all rapid games, depth 12) → `select.py` (≈100 most instructive games) →
   `deep.py` (depth 20–22) → `aggregate.py` / `stats2.py` / `moments.py`.
3. **Write the profile** in `references/93-player-profile.md` (a template): accuracy by
   phase, openings actually played, conversion, blunder profile, time usage, ranked
   weaknesses, map to lessons.
4. **Build the player's curriculum** — `references/96-curriculum.md` is a starter template
   (36 lessons, 5 phases, from Rozman + Capablanca + Euwe, written for roughly 800–1300). Use
   the profile to reshape it for this player: keep, drop, reorder or add lessons (a 1500+
   player needs harder material and other books; a 900 player needs longer in phases 1–2).
   Record the final sequence in `references/97-progress.md` (copy the template), and read
   `references/98-study-plan.md` for the learning loop (no timeline — the student sets the pace).

## How a lesson is built (the full recipe)

0. **Warm-up (retrieval, 3–5 min)** — two positions from `scripts/deck.py due` (one from the
   last lesson, one older). The student solves, you correct, write `deck.py result <id>
   pass|fail` — no teaching yet.
1. **Pick the lesson** — read `97-progress.md`, take the first lesson not marked `done`;
   load its card in `96-curriculum.md`, every reference the card cites (`Source`, `Euwe`,
   `More`), the phase's reading in `98-study-plan.md` §6, and the player profile
   (`93-player-profile.md`).
2. **Teach the idea (3–5 min)** — the one idea from the book (quote the chapter), then 2–3
   worked examples (from the book or the student's own games; one from the card's Euwe line,
   "cover the master's move, guess, compare").
3. **Choose the practice** — 6–8 positions, ONE theme, 2–4 moves deep, easiest first:
   - **Official Lichess Practice** — the `**Lichess practice**` link on the lesson card
     (lichess.org/practice). Official interactive lesson: safe, no vetting needed, just
     match the level (skip the basic chapters for a strong player). First choice when the
     card has one.
   - **Lichess puzzle API** — `GET /api/puzzle/next?angle=<theme>&difficulty=easier`
     (themes: `fork`, `pin`, `skewer`, `discoveredAttack`, `mateIn2`, …; dedupe by id) —
     themed, graded, instant feedback; the main supply when the card has no official lesson.
   - **Public studies** — `web_search("site:lichess.org/study <theme>")` →
     `study_tools.py fetch <id>` → `python3 scripts/verify_study.py <id> --depth 14` →
     read it for level, language and size (`95` §9). Never assign an unvetted study.
   - **Build a gamebook study** — chosen positions → PGN → `study_tools.py create` +
     `import <id> file.pgn --mode gamebook` (instant right/wrong feedback, no clock).
   - **The student's own games** — only as the last one or two reps of the same themed set
     (`95` §5); never the lesson itself and never a mixed "your blunders" quiz.
   - **Every position goes into the deck** (`deck.py add`: FEN, solution line, motif,
     source) so the theme returns at 1/3/7/21 days (`98` §8).
4. **Teach-back** — one question: the student names the motif / says the idea in their own
   sentence. If they cannot, the lesson stays `doing`/`review` (not `done`).
5. **Debrief** — what was missed, one takeaway; log it in `97-progress.md` (lesson record:
   warm-up score, practice score, missed deck ids, teach-back words, Euwe class; plus a line
   in the session log) and the deck sets the review dates (1 / 3 / 7 / 21 days).
6. **Homework** — the practice link or the study URL (credit the author) so the student can
   redo it between chats.

Never mix themes; never a one-move quiz with no concept; never a numbered "fix list"; never a
lesson built out of the student's own blunders (`98` §8). Offer the between-session kit once
(`98` §3); if the student declines, drop it.

**Ask before you tell — at every step, not just puzzles.** Before an idea is explained or an
answer revealed, ask ONE question and let the student commit: "what forcing moves do you
see?", "what does the last move threaten?", "what are your two candidates?", "what does this
move do?" Then correct — never answer your own question. It is Euwe's cover-the-move drill
applied to the whole lesson: the student remembers what they worked out themselves, and the
teacher hears which step broke (missed the check? didn't see the bishop?) instead of only a
wrong move.

## How to Run

```bash
# single game review (accuracy + ranked mistakes with the engine's better move)
python3 <skill_dir>/scripts/analyze_game.py --games ~/.hermes/chess/data/games-YYYY-MM.json --last --depth 14

# whole-archive profiling (see 94) — CHESS_USER = chess.com username
export CHESS_USER=<username> CHESS_HOME=~/.hermes/chess STOCKFISH=~/.local/bin/stockfish
python3 <skill_dir>/scripts/profile/screen.py --depth 12 --workers 9 --threads 2
python3 <skill_dir>/scripts/profile/select.py
python3 <skill_dir>/scripts/profile/deep.py --depth 22 --workers 16 --threads 1 --hash 128
python3 <skill_dir>/scripts/profile/aggregate.py

# live classroom (Lichess bot API) — token: $LICHESS_TOKEN or ~/.hermes/chess/lichess_token.txt
python3 <skill_dir>/scripts/lichess_bridge.py events --auto-accept --only <student>
python3 <skill_dir>/scripts/lichess_bridge.py stream <gameId> --after 0

# studies (gamebook interactive lessons) — token with study:write
python3 <skill_dir>/scripts/study_tools.py create "Chess Class 1 — the fork"
python3 <skill_dir>/scripts/study_tools.py import <studyId> lesson.pgn --mode gamebook

# position deck: the review queue is this file (python with python-chess)
python3 <skill_dir>/scripts/deck.py due              # warm-up positions due today
python3 <skill_dir>/scripts/deck.py result <id> pass|fail
python3 <skill_dir>/scripts/deck.py stats            # counts, due, retention %
```

## Quick Reference — reference files (load only what the question needs)

### Teaching core
- `references/01-rozman-how-to-win.md` — Rozman, *How to Win at Chess* (2023): golden moves, mates from 3 pieces up, CCA ladder, trade table, move checklist. → how to play, basic plans, first lessons.
- `references/02-capablanca-fundamentals.md` — Capablanca, *Chess Fundamentals* (1921): §1–33, opposition rule, "a unit that holds two", B-vs-N gradient, decision rules, drill order. → endgames, classical principles.
- `references/11-euwe-master-vs-amateur.md` — Euwe & Meiden: 25 master-vs-amateur games, 16 error signatures, punishment rules, conversion. → "why do amateurs lose".
- `references/14-logical-chess.md` — Chernev, *Logical Chess: Move by Move* (1957): 33 complete games with every move explained (quiet ones included), the rules Chernev keeps repeating, the active-reading protocol. Games in `references/games/logical-chess-33-games.pgn`. → model games for L19–L24 and "why is this move played?" examples anywhere.
- `references/15-winning-chess-tactics.md` — Seirawan & Silman, *Winning Chess Tactics* (1994): the motif workbook — definitions, how-to-find procedures and exercises per motif (double attack, pin, skewer, king tactics, deflection, battery, pawns, decoy, clearance, x-rays/windmills, zwischenzug, draws) + test sets. → the drill supply for L1–L10, L12.
- `references/16-silman-complete-endgame-course.md` — Silman, *Silman's Complete Endgame Course* (2007): endgames graded by rating band (Unrated → 2200+), tests at the end of each part; read the whole band map, teach only the student's band (for ~1100–1300 the early parts). → L11–L18 endgames, L33 conversion.
- `references/17-winning-chess-strategies.md` — Seirawan & Silman, *Winning Chess Strategies* (1994): named principles per chapter (static vs dynamic advantages, conversion, stopping counterplay, where the pieces go, superior minor pieces, pawns, targets, territorial domination, attack conditions, faulty strategies). → L25–L32 strategy phase, conversion, defence, checklist.
- `references/18-simple-chess.md` — Stean, *Simple Chess* (1978): the short positional classic — outposts, weak pawns, open/half-open files, minority attack, colour complexes, space, with the 3-step open-file test. → L18, L19, L25–L32, L35.
- `references/90-teaching-playbook.md` — lesson format, behaviour rules, how to read the profile, what NOT to do.
- `references/93-player-profile.md` — the player profile template to fill from the pipeline (run the pipeline, then fill every `<...>`).
- `references/94-rapid-analysis-pipeline.md` — the batch profiling pipeline (screen → select → deep → aggregate), engine parallelism settings, selection rules, python-chess / mate-score pitfalls.
- `references/95-live-classroom.md` — live teaching infra: Lichess bot account + `lichess_bridge.py` (stream · move · chat · challenges, 20 s challenge-expiry trap, auto-accept watcher), the watcher→analysis→reply loop, Lichess **study gamebook** interactive lessons via API (`study:write`, `study_tools.py`), study quirks, public-study search + vetting (`scripts/verify_study.py`), mining positions from games.
- `references/96-curriculum.md` — a 36-lesson curriculum **template** from **all 8 learning books** (5 phases: tactics, endgames, opening principles, middlegame strategy, putting it together), written for ~800–1300 players; the order is the course and the profile tunes the emphasis; each lesson card has a `**Source**` line (Rozman/Capablanca), an `**Euwe**` line (game G1–G25 or section) and a `**More**` line (the five added books: `14`–`18`), the one idea, pitfalls, practice brief, mastery test; plus the Euwe model-game strand (core 12), the Chernev strand (PGNs in `references/games/`) and Euwe's error classes.
- `references/97-progress.md` — the course tracker template (no calendar): 36 lessons, phase progress, the lesson record and Euwe error-class tally (the review queue is the deck), the Euwe 12-game strand + Chernev strand (games in `references/games/`), benchmarks (checked when the student asks), progress notes + session log.
- `references/98-study-plan.md` — **the learning guide, not a schedule**: what improvement looks like, the six learning rules (one idea per lesson, retrieval warm-up, spacing, guess-before-told, error classes, teach-back), the lesson loop, how the teacher uses each book (the student is never assigned reading), the 1/3/7/21 retrieval rhythm, what to load per phase, how to check progress when asked, play rules (15+10, checklist, 10-second reset), and an optional pacing note used only if the student asks.
- `references/99-library-gaps.md` — library audit + shopping list: what the 18 books cover, the remaining instruction gaps, Priority A/B/C books with levels and where each plugs into the lessons, what to skip now, file-naming for new PDFs, sources.
- `references/92-glossary.md` — chess terms used across the references. → explaining a word.
- `references/91-engine-checks.md` — Stockfish opening-verdict table, `(verify: engine)` convention, recipe to test any claim. → checking old theory.
- `references/deck.json` + `scripts/deck.py` — the position deck and the review queue (every lesson's practice positions; `due` opens the chat, `result` writes back). → warm-ups, retrieval, `stats`.

### Attacking play
- `references/08-tal-attack.md` — Tal & Damsky, *Attack with Mikhail Tal*: 9 "symptoms" (king in centre, breakthrough, assault ratio, trajectories, lines, outposts, defenders, royal court, fortress walls) + 36 exercises. → how to attack.
- `references/05-alekhine-master-of-attack.md` — Raetsky & Chetverik exercise book: 153 puzzles, "Beating Alekhine", endgame chapter. → puzzle drills.
- `references/06-nezhmetdinov-super-nezh.md` — Pishkin, *Super Nezh*: bio, calculation method, motif catalogue, 26 model games.
- `references/10-nezhmetdinov-best-games.md` — Nezhmetdinov's own annotated best games (adds his self-criticism, other games; complement 06).

### Alekhine
- `references/03-alekhine-107-battles.md` — *107 Great Chess Battles*: his method in the notes, sacrifice taxonomy, 20 model games, motif index.
- `references/04-alekhine-best-games.md` — Batsford *Best Games* with **Nunn's engine-era corrections** — the list of where Alekhine's own analysis was wrong.
- `references/07-alekhine-my-best-games-1908-1937.md` — the full two-volume original: endgame appendix, technical endings, self-criticism, preparation stories.

### Tal, Fischer, and the Soviets
- `references/09-tal-life-and-games.md` — Tal's autobiography + his own annotated games (the man, method, matches).
- `references/12-fischer-profile.md` — Brady, *Profile of a Prodigy*: Fischer's method (dossiers, preparation, "practice, study, talent"), 22 model games.
- `references/13-russians-vs-fischer.md` — the Soviet campaign vs Fischer: preparation machine, 30 model games, 1972 post-mortem.

## Procedure

1. **Answer from the reference, not from memory.** Load the matching file(s); answer in
   plain language for a club player, name the motif/line, cite the source ("Capablanca's
   rule", "Tal ch.3 assault ratio").
2. **Old book claim → engine first.** Anything marked `(verify: engine)` is a hypothesis:
   run Stockfish (depth noted) before repeating it as fact; quote −/+ with the depth.
3. **Game review.** `scripts/analyze_game.py --last --depth 14` → pick the 2–3 costliest
   moments → tie each to a concept → one drill to finish.
4. **Lesson chats.** One chat = ONE lesson from `96-curriculum.md`. Open `97-progress.md` to
   find the first not-`done` lesson, load that lesson's source references (Rozman/Capablanca +
   Euwe, and the `More` lines) and the phase's reading in `98-study-plan.md` §6, then teach:
   warm-up (2 positions from `scripts/deck.py due`; record `deck.py result`) → concept (3–5
   min; ask first) → 2–3 worked examples (one from the Euwe line; the student guesses first)
   → 6–8 practice positions of that single theme (2–4 moves deep), every one added to the
   deck → teach-back → debrief logged in `97-progress.md` (lesson record) with the deck
   setting the review dates. Ask before you tell at every step. Never mix themes, never a
   one-move quiz with no concept, never a numbered "fix list", never a lesson built out of
   the student's own blunders (`98` §8). Offer the between-session kit once (`98` §3); if the
   student declines, drop it.
5. **Profile rebuild / whole-archive analysis.** Follow `94-rapid-analysis-pipeline.md`:
   screen all games at low depth → pick the most instructive slice by rule (not most
   recent) → deep pass at **depth 20–22** with many 1-thread engines → aggregate → write /
   refresh `93-player-profile.md` and the priority map in `97-progress.md`. Never quote a
   selected-sample rate as the player's base rate.
6. **Adding a book.** Text PDFs: PyMuPDF `page.get_text()`. Scans: render at 200 dpi
   greyscale → `tesseract - - -l eng --psm 3` with **`OMP_THREAD_LIMIT=1`** per worker
   (without it Tesseract spawns per-core threads and thrashes). One .txt per book with
   `===== PAGE n =====` markers in `~/.hermes/chess/texts/`; one subagent per book via
   `delegate_task`; **at most 2 children at a time** (provider rate limits). The 18 books in
   this skill are already distilled into `references/01`–`18`.
7. **Live play / interactive lessons.** Load `95-live-classroom.md`: Lichess bot API
   (stream · move · chat · FEN challenges, auto-accept watcher) → one position at a time →
   a background watcher wakes the agent when the move arrives → Stockfish eval → teacher
   note in chat → reply move → next watcher. For drills prefer a Lichess study in
   **gamebook** mode (interactive lessons: instant right/wrong feedback, no clocks).
8. **Study guidance / pacing (no timeline).** Load `98-study-plan.md` + `97-progress.md`. Say
   which lesson is next, what the phase's references are and what the deck holds due
   (`deck.py due`).
   **Never impose a calendar, a week count, a deadline or a scheduled checkpoint** — the
   student sets the pace; a gap costs nothing. Only if the student asks for a plan: offer a
   rhythm as a suggestion ("2–3 sessions a week, 45–60 min, one 15+10 game + review") and say
   plainly it is optional (§8). When the student asks "how am I doing", re-run the pipeline on
   recent games (`94`, depth 20–22), compare with `98` §1, update the benchmark row in `97` and
   `93`/`90` — never as a scheduled test.

## Pitfalls

- **PDF text layers drop diagrams and game scores** (Capablanca Ch.7 image-only; many
  scores OCR-garbled) — put a game on a board / PGN before quoting moves to the student.
- **Pre-engine books are wrong in places** — Nunn's notes correct Alekhine; Tal/Nezh `!`
  are hypotheses until Stockfish confirms.
- **OCR text is noisy** — don't quote a move sequence without checking.
- Old books use **descriptive notation** (P-K4); modern books use algebraic.
- `(verify: engine)` marks are deliberate, not decoration — check them.
- Use the python that has python-chess (a venv, or `/usr/bin/python3` on some systems).
- **Deep-analysis params: depth 20–22, 16 workers × 1 thread, Hash 128** — 4-thread
  engines halve throughput at the same depth, and depth 25 flags mistakes a ~1100 player
  cannot act on.
- **Never answer "how do I improve" with a numbered fix list** — turn each diagnosis into
  a position played live with feedback (`95-live-classroom.md`).
- **Never use a puzzle-rating gap as a diagnosis** — puzzle ratings normally sit well above
  rapid ratings; the gap says nothing about board discipline.
- **Check for an existing play API before building a board UI** — chess.com has no play
  API; the Lichess Board/Bot API does (`95-live-classroom.md`).
- **A bot→human challenge expires after ~20 s unseen** — have the student challenge the
  bot and auto-accept it in the event watcher.
- **Lesson format is fixed**: concept first, one theme per lesson, multi-move practice, and a
  teach-back before `done`. Five unrelated one-move "find the best move" puzzles is an exam,
  not a lesson.
- **Never require a book.** Every reference is a self-contained digest (rules, quotes, examples,
  drills); the books are not shipped. If a detail is missing, get the position from Lichess
  Practice / puzzle API / a vetted study or the student's own games, and engine-check it.
- **Use every book the card cites** — a one-book lesson is a bug; every card has `Source`,
  `Euwe` and `More` lines to load (say so when a book has no material for that theme).
- **Euwe's OCR is two-page spreads** — page pairs repeat (Games 19–20, 25 region) and some move
  numbers are off by 10. Quote moves from the algebraic score in `11`, never the OCR.
- **The review queue is not optional — and it is the deck, not prose.** No lesson is `done`
  without the teach-back and a later retrieval (`98` §5). Positions live in
  `references/deck.json`; `scripts/deck.py due` opens every lesson chat, `result` writes the
  outcome back (1/3/7/21/45/90 days). A prose queue or an empty table means the spacing
  cannot run.
- **Never build a lesson or a quiz out of the student's own blunders.** Lessons are
  fundamentals on ONE theme with themed repetition; a position from their games is at most
  the last one or two reps of that same themed set (`98` §8). Correcting one old move teaches
  no pattern.
- **Offer the between-session kit once.** If the student declines, drop it and do not raise
  it again (`98` §3).
- **Ask before you tell — never answer your own question.** Concept, example and practice
  each open with one question and the student's answer before anything is revealed (`98` §2
  rule 4, `96` lesson format). Telling first turns the lesson back into a lecture.
- **Do not widen the reading list mid-block** — `99` is for between blocks.

## Verification

```bash
printf 'position startpos\ngo depth 12\nquit\n' | ${STOCKFISH:-stockfish} | grep bestmove
python3 <skill_dir>/scripts/analyze_game.py --games <file.json> --last --depth 10 | head -5
# reference index ↔ files must reconcile (empty diff prints INDEX_OK)
diff <(grep -o 'references/[0-9][0-9]-[0-9a-z-]*\.md' <skill_dir>/SKILL.md | sort -u) \
     <(ls <skill_dir>/references/*.md | sed 's|.*/||; s|^|references/|' | sort) && echo INDEX_OK
# deck: parses, due queue works, stats print
python3 <skill_dir>/scripts/deck.py stats
```
Both engine commands return output; `skill_view(name="chess-mastery")` lists every
`references/` file above.
