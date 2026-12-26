# 98 — The study plan: 12 weeks, three learning books (TEMPLATE)

How the 36 lessons in `96-curriculum.md` become a working week: what the student reads and
plays alongside them, how the lessons are retrieved so they stick, and how the block is
measured. Fill §1–§2 from `93-player-profile.md` after the profiling pipeline (`94`); keep the
rest of the structure. Teaching voice and rules: `90-teaching-playbook.md`.

## 1. Where the student starts (fill from the profile)

| Metric | Baseline |
|---|---|
| Rapid / blitz / puzzle rating | from the profile |
| Accuracy (and by phase) | from the profile |
| Blunders per game | from the profile |
| Error peak (move band) | from the profile |
| After an opponent blunder | from the profile |
| Conversion from +3 | from the profile |
| Time per move / games lost on time | from the profile |
| Repertoire | from the profile (what they actually play) |

Then write one sentence: which phase is the weak one, and which metric is the top leak. The
plan is front-loaded on that leak — the rest of the course is paced evenly.

## 2. Targets for the 12-week block

Targets, not promises — set each one from the baseline and check them at weeks 4, 8, 12 on the
games played during the block (same pipeline and depth as `94`).

| Metric | Baseline | Week 12 target |
|---|---|---|
| Lessons done | from profile | **36 of 36** (L2 confirmed, L36 exam ≥ 4/5) |
| Blunders / game | from profile | at least 25 % lower |
| Accuracy | from profile | at least +1 point |
| After opponent blunder | from profile | at least 25 % lower |
| Conversion from +3 | from profile | at least +7 points |
| Practice games at 15+10 | mixed | **all of them** |
| Euwe core games studied | 0 | **12 of 12** |

## 3. The shape of a week

**Full week (~4 h, the default):** 3 lesson sessions × 45–60 min · 1 practice game + 10-min
review · 10–15 min puzzles on 5 days.

**Minimum week (busy / travelling):** 1 lesson, one puzzle set, no game. Do not double up to
"catch up". A lost week just extends the block by a week — the plan is 12 weeks of *work*,
not 12 calendar weeks.

| Block | When | What |
|---|---|---|
| Lesson A | Mon/Tue | next lesson from `96` (warm-up → concept → examples → practice → teach-back) |
| Lesson B | Wed/Thu | next lesson |
| Lesson C | Fri/Sat | next lesson + the review queue |
| Game day | Sun | one 15+10 game with the L35 checklist written for the first 15 moves → 10-min review: 2–3 costliest moments only (`analyze_game.py --last --depth 14`) |
| Daily | any 5 days | 10–15 Lichess puzzles (2–4 moves deep); **name the motif after every miss** |

Why these numbers: Euwe's own study ritual is a first pass for moves and reasons, a second
pass for variations, and guessing the master's move before looking (p. xxix–xxxi); Rozman
prescribes 1,000+ puzzles, not 100 (ch. 14), and one first move repeated (ch. 9); Capablanca's
method is positions without the answers — "one cannot know too many" types of position
(ch. 3). The weekly shape is those three rules turned into a calendar, sized for a working
adult (3 sessions, not 7).

## 4. How to study each book

**Euwe — *Chess Master vs Chess Amateur* (the model-game laboratory).**
- One game a week (the 12-game strand in `96`), in Euwe's order: first pass moves + reasons,
  second pass variations only.
- **Cover the master's move**: read the first moves, cover the next, guess it, compare. This
  is the "guess-the-move" drill; do it for the 12 core games, 10 moves at a time.
- After each game, tag the amateur's errors with Euwe's three classes (aimless / material over
  development / tension–diagonal–king) and ask which **lesson** each belongs to.
- One rule from the preface to carry into play: *always play the best move, whatever the
  opponent* (§8) — no gambling on their blunder.

**Capablanca — *Chess Fundamentals* (the principles and the endgames).**
- Read one section, then **set the position up and build the plan before reading the moves**
  (his exercise style, ch. 6 §32). The extraction lost the diagrams and scores — rebuild any
  line on a board / from PGN before quoting it.
- His decision rules (`02` → "Decision rules to carry forward") are the ones to memorise:
  free pawn, opposition, count the race, bishop vs knight by pawns on one or two wings.
- The 14 illustrative games are reference material; six of them are his losses — read those
  for the reasons, not the result.

**Rozman — *How to Win at Chess* (the ladder).**
- It is the trainer's script: the drill order at the end of `01` (three-piece mates → solo-act
  and two-piece mates → four defences → fork/pin/skewer/discovered → CCA → puzzle volume →
  trade table → checklist).
- CCA is the single habit (ch. 14); the checklist (ch. 15) is the pre-move routine.
- One first move repeated; no new openings this block (ch. 9).

**The rule all three share:** active recall, not reading. Cover the answer; say the idea out
loud; come back to the same position later. (This is also the best-supported finding in
learning research — retrieval practice and spacing beat rereading.)

## 5. Retrieval and the review queue

Every lesson ends by scheduling its review. The review queue lives in `97-progress.md`; a
lesson chat opens with two positions from it (3–5 min).

| Review | When | What |
|---|---|---|
| 1st | next session | one position from the lesson |
| 2nd | +3 days | one position |
| 3rd | +7 days | one position |
| 4th | +21 days | one position, mixed with another theme |

If the student misses a review position, the lesson goes back to `doing` (not `done`) and
returns to the queue. If a lesson's review is never missed after 21 days, it retires from the
queue.

## 6. The reading track (one chapter set per week)

| Wk | Lessons | Read this week | Euwe game (one a week, the core 12) |
|---|---|---|---|
| 1 | L1–L3 | Euwe intro p. ix–xxxi · Capablanca ch. 1 · Rozman ch. 14 | G3 (fork, holes) |
| 2 | L4–L6 | Capablanca ch. 1–2 · Rozman ch. 7 | G7 (windmill / discovered check) |
| 3 | L7–L9 | Capablanca ch. 2 · Rozman ch. 7, 14 | G19 (Bxh7+ conditions; castling into attack) |
| 4 | L10–L12 | Capablanca ch. 1 · Rozman ch. 5–6 | G1 (the mating pattern) |
| 5 | L13–L15 | Capablanca ch. 2 · Rozman ch. 13 | G25 (first pass) |
| 6 | L16–L18 | Capablanca ch. 2, ch. 5 · Rozman ch. 13 | G15 (knight vs bad bishop) |
| 7 | L19–L21 | Capablanca ch. 1 §6–7 · Rozman ch. 2–3 | G10 (3...h6 and the Italian) |
| 8 | L22–L24 | Capablanca ch. 6 §32 · Rozman ch. 9–11 | G11 (Morphy: development over material) |
| 9 | L25–L27 | Capablanca ch. 6 · Rozman ch. 8, 15 | G13 (anti-fianchetto / weak squares) |
| 10 | L28–L30 | Capablanca ch. 6 · Rozman ch. 15 | G23 (accumulation of force) |
| 11 | L31–L33 | Capablanca ch. 4–5 · Rozman ch. 15 | G24 (open lines for the attack) |
| 12 | L34–L36 | Capablanca ch. 4 · Rozman ch. 15 checklist | G2 (the mate you must not allow) |

The week's game is the core game nearest that week's lessons (anchors in `96` → "The Euwe
strand"). The other 13 games are reference, pulled in when a lesson card cites them. G25 gets
two passes (weeks 5 and 6) because it is the whole rook-and-pawn lesson in one game.

## 7. Play track — the rules for the hour actually played

- **15+10 for practice** — the profile's time-control comparison shows the cleaner play; 10+0
  only as speed work.
- Write the L35 checklist for the first 15 moves: ① What does the opponent want? ② CCA for me.
  ③ Evaluate candidates. ④ If nothing forces: improve.
- **After the opponent blunders: 10-second reset** — re-run CCA before taking the gift; the
  profile's post-blunder rate is the single biggest number to move.
- Under 60 s on the clock: simple moves only.
- Spend the clock in the error-peak move band from the profile.
- One game review a week, and only the 2–3 costliest moments; tie each to a lesson and a drill.

## 8. Checkpoints

Measured on the games played in the block (same pipeline as `94`, depth 20–22) — not on the
old archive.

**Week 4 (after L12):** 12 lessons; in a fresh middlegame the student lists checks/captures in
under a minute; names 4 tactical motifs and 2 mate patterns unprompted; blunder rate on the
track to the target; every practice game 15+10; Euwe G1, G2, G3, G7, G19, G24 covered.

**Week 8 (after L24):** 24 lessons; post-blunder and conversion metrics moving; one repertoire
card (L24) written from their own games; 8 Euwe games covered.

**Week 12 (after L36):** 36 lessons; L36 exam ≥ 4/5; the §2 targets met; 12 Euwe games covered;
re-run the profile pipeline (`94`) and refresh `93` + `90` with the new all-archive numbers.

If a checkpoint misses: do not add lessons. Diagnose which metric missed, pick the matching
lessons from `96` ("Map of the data to lessons"), and repeat their practice for one week.

## 9. Pace and exceptions

- One chat = one lesson (`SKILL.md`, Procedure 4). A lesson is `done` only after the teach-back
  and a clean retrieval later; otherwise `review`.
- If the student has < 30 min: warm-up + concept + 3 positions, then stop — log the lesson as
  `doing`.
- If a lesson is clearly already solid (e.g. endgames), do the teach-back + 2 hard positions
  and mark it `done` in 15 min; spend the saved time on the weak phase.
- If they ask for a side question, answer it and come back; if it is a different theme, put it
  in the queue for its own lesson.
- If a week collapses: next session = the last unfinished lesson, not a "catch-up" double.

## 10. What this plan does not do

- No opening theory beyond L22–L24, no new openings, no repertoire expansion.
- No blitz as practice; no 30-minute puzzle marathons without naming motifs.
- No engine dumps at depth 25; no numbered "fix list" (`90` → behaviour rules).
- No reading-list bloat: three learning books + the 12 game strand are the core;
  `99-library-gaps.md` is optional until this block is finished.

## 11. Where it is tracked

`97-progress.md`: lesson status, review queue, Euwe strand, the 12-week plan table, weekly
marks, benchmarks. Session log at the bottom.

## 12. How a session runs (the short version)

Warm-up (2 queue positions) → concept (one idea, 3–5 min, cited) → 2–3 worked examples (one
from the Euwe line, guess-the-move) → 6–8 practice positions of ONE theme, 2–4 moves deep →
teach-back → debrief + log + schedule the reviews. Never mix themes; never a one-move quiz
with no concept; never a "fix list".
