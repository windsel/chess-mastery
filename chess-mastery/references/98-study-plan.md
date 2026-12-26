# 98 — The learning guide: how to study and how to teach (TEMPLATE)

**No timeline, no deadlines.** Nothing in this file is a calendar the student has to keep. A
lesson is one chat; the 36 lessons in `96-curriculum.md` are a path, not a schedule. The
teacher offers a rhythm only if the student asks for one (§8) — otherwise the student sets the
pace, and a gap between sessions costs nothing. Fill §1 from `93-player-profile.md` after the
profiling pipeline (`94`); keep the rest of the structure. Teaching voice and rules:
`90-teaching-playbook.md`.

## 1. What improvement looks like (the numbers, not a deadline)

| Metric | Baseline | What better looks like |
|---|---|---|
| Ratings (rapid / blitz / puzzles) | from the profile | the same habits show up in rated games |
| Accuracy (and by phase) | from the profile | the weak phase moves toward the others |
| Blunders / game | from the profile | at least 25 % lower |
| Error peak (move band) | from the profile | flat across the move ranges |
| After an opponent blunder | from the profile | takes most, blunders rarely |
| Conversion from +3 | from the profile | at least +7 points |
| Time per move / games lost on time | from the profile | time spent in the error band |
| Repertoire | from the profile | same openings, known plans |

Then write one sentence: which phase is the weak one, and which metric is the top leak. The
teaching is front-loaded on that leak — the rest of the course is paced evenly.

## 2. The learning rules this guide is built on

1. **One idea per lesson.** The student leaves with one sentence they can say back.
2. **Retrieval beats rereading.** Every lesson opens with two positions from the deck's due
   queue (`deck.py due`), before any teaching. That is the testing effect: you remember what
   you pull out, not what you read.
3. **Spacing.** Each lesson is retrieved again on a 1 / 3 / 7 / 21-day rhythm (after the
   lesson, a few days later, a week later, three weeks later). It is a memory rule, not a
   deadline: a missed review simply goes back in the queue.
4. **Guess before you are told — at every step, not just puzzles.** Euwe's own drill
   (p. xxxi): cover the master's move, say what you would play, then compare. Same for the
   concept ("what forcing moves do you see?"), the examples ("what does this move do?") and
   the puzzles: the student commits an answer before anything is revealed; the teacher never
   answers their own question. They remember what they worked out, and the teacher hears
   which step broke.
5. **Errors get classified, not scolded.** Euwe's classes — (a) aimless, (b) material over
   development, (c) tension–diagonal–king — tell us the next lesson (`96`, `11`).
6. **Mastery = teach-back + a clean retrieval later**, not pages read or puzzles solved.
   A lesson stays `doing`/`review` until both happen.

## 3. The lesson loop (teacher side)

0. **Warm-up** — two positions from the deck's due queue (`scripts/deck.py due`, 3–5 min).
   Student solves, teacher corrects, writes `deck.py result <id> pass|fail`. No teaching yet.
1. **Concept** — one idea from the card's cited book (3–5 min), in plain words. Open with a
   question about the position before naming the idea ("what forcing moves do you see?").
2. **Examples** — 2–3 worked examples, one from the card's Euwe line (guess-the-move; games in
   `references/games/euwe-master-vs-amateur.pgn`). Ask before showing a move ("what would you
   play? what does this move do?"); the student commits, then you compare.
3. **Practice** — 6–8 positions, ONE theme, 2–4 moves deep, easiest first. Every position goes
   into the deck (`deck.py add`: FEN, solution line, motif, source) so it comes back as
   review. Immediate right/wrong feedback; if the student misses, drop to an easier position
   of the same theme and retry — that repetition is what builds the pattern.
4. **Teach-back** — "say the idea in your own words / name the motif" (one question).
5. **Debrief** — what was missed, one-sentence takeaway, log in `97-progress.md` (warm-up
   score, practice score, missed ids, teach-back words, Euwe class), set the review dates.

After the lesson the teacher looks at the student's next games for the same motif: when it
shows up, ask for it before giving the answer, and add that position to the deck as one more
rep of the theme. That is the loop closing — teach, see it in play, retrieve it.

**The between-session kit — offer only.** A one-page routine the student can run without the
teacher: (1) before every move — CCA, what does his last move threaten, 2–3 candidates,
verify the line; (2) after every rated game (5 min) — find the turning point, name Euwe's
class, write the rule in one sentence; (3) off days — 10–15 puzzles of the current theme,
name the motif after every miss; (4) practice games at 15+10. Offer it once at the end of a
lesson. If the student accepts, fine; if not, drop it and do not raise it again.

## 4. How the teacher uses each book — the student is never assigned reading

The books are **the teacher's material**: the teacher reads and distils them, then brings the
idea, the examples and the exercises into the lesson. The student is not asked to read
anything (they may read a book if they want to — it is never assumed and never homework).
Every reference is standalone — the content is in the file, the page numbers are provenance.
Game scores for the two model-game strands are in `references/games/`.

**Euwe — *Chess Master vs Chess Amateur* (the model-game laboratory, `11`).**
- First pass for the moves and the reasons, second pass for the variations (p. xxix–xxxi).
- **Cover the master's move**: read the first moves, cover the next, guess it, compare —
  10 moves at a time.
- After each game, tag the amateur's errors with the three classes and ask which lesson
  each belongs to.
- One rule from the preface: *always play the best move, whatever the opponent* (§8).

**Capablanca — *Chess Fundamentals* (principles and endgames, `02`).**
- Read a section, then **set the position up and build the plan before reading the moves**
  (his exercise style, ch. 6 §32). The extraction lost the diagrams and scores — rebuild any
  line on a board / from PGN before quoting it.
- The decision rules (`02` → "Decision rules to carry forward") are the ones to memorise.
- The 14 illustrative games are reference; six are his losses — read those for the reasons.

**Rozman — *How to Win at Chess* (the ladder, `01`).**
- The trainer's script: the drill order at the end of `01` (three-piece mates → solo-act and
  two-piece mates → four defences → fork/pin/skewer/discovered → CCA → puzzle volume → trade
  table → checklist).
- CCA is the single habit (ch. 14); the checklist (ch. 15) is the pre-move routine.

**Chernev — *Logical Chess: Move by Move* (`14`).**
- 33 complete games with every move explained, quiet ones included. Read with the board, one
  game per sitting: cover the next move, guess, then read why it was played (pairs with
  Euwe's method). Games in `references/games/logical-chess-33-games.pgn`.
- Its teaching is the habit of asking "why is this move played?" of every move.
- Use it as the model-game strand for the opening lessons (L19–L24) and the bridge from
  rules to plans.

**Seirawan & Silman — *Winning Chess Tactics* (`15`).**
- Work it as a workbook: one motif chapter per lesson, solve the positions on a board before
  reading the answer; name the motif after every miss.
- It supplies the exercises Rozman's CCA calls for: double attack/fork, pin, skewer, king
  tactics, deflection, battery, pawns, decoy, clearance, x-rays/windmills, zwischenzug, draws.

**Silman — *Silman's Complete Endgame Course* (`16`).**
- Organised by rating band. **Read everything, teach only the band:** the reference maps
  every part, but for a ~1100–1300 student only the 1000–1400 material is assigned (K+P,
  basic rook endings, zugzwang); higher bands are reference for later.
- Read a section with the board, play the positions out, stop at the band.

**Seirawan & Silman — *Winning Chess Strategies* (`17`).**
- One chapter per strategy lesson (L25–L32): the importance of strategy, making the most of
  a material advantage, stopping counterplay, where the pieces go, superior minor pieces, how
  to use pawns, creating targets, territorial domination, attacking the king, faulty
  strategies.
- Its strength is naming the plan for each type of position in words a club player can use.

**Stean — *Simple Chess* (`18`).**
- One idea per page: weak squares, outposts, weak pawns, open/half-open files, minority
  attack, colour complexes, space. Argument first, then one model position.
- Read it after *Winning Chess Strategies*, or beside L25–L32 as the deeper "why".

**The rule all the books share:** active recall, not reading. Cover the answer; say the idea
out loud; come back to the same position later. (This is also the best-supported finding in
learning research — retrieval practice and spacing beat rereading.)

## 5. Retrieval and the review queue

The queue is not prose — it is the deck at `references/deck.json`, driven by
`scripts/deck.py`:

```bash
deck.py due [--count N]           # positions due today, oldest first (the warm-up)
deck.py result <id> pass|fail     # record an attempt; sets the next due date
deck.py list --lesson 2           # what the deck holds for a lesson
deck.py stats                     # counts, due today, retention %, most-missed
```

| Review | When | What |
|---|---|---|
| 1st | next session (1 day) | one position from the lesson |
| 2nd | 3 days later | one position |
| 3rd | 7 days later | one position |
| 4th | 21 days later | one position, mixed with another theme |
| 5th–6th | 45, then 90 days | the same |

A pass moves the position to the next interval. A fail puts it back tomorrow, resets the
chain and counts a lapse — and the lesson goes back to `doing` (not `done`). A position that
is never missed after 90 days retires (it stays in the deck, no longer due). A lesson chat
opens with the due queue; if nothing is due, pick one deck position at random.

A position from the student's own games enters the deck only as one more rep of the theme it
belongs to — see §8.

## 6. What the teacher loads for each phase (the student is not given reading)

No calendar: this says what the *teacher* has at hand for each part of the course, not when.

| Phase (lessons) | Teacher's references | Model games |
|---|---|---|
| Phase 1 — tactics (L1–L12) | Rozman ch. 5–7, 14 · Capablanca ch. 1–2 · Winning Chess Tactics (motif chapters) · Euwe intro | Euwe G1, G2, G3, G7, G19, G24 |
| Phase 2 — endgames (L13–L18) | Capablanca ch. 2 · Rozman ch. 13 · Silman to the student's band | Euwe G25, G15 |
| Phase 3 — openings (L19–L24) | Capablanca ch. 1, ch. 6 §32 · Rozman ch. 2–3, 9–11 · Logical Chess | Euwe G10, G11, G5, G13 |
| Phase 4 — strategy (L25–L32) | Capablanca ch. 5–6 · Rozman ch. 8, 15 · Winning Chess Strategies · Simple Chess | Euwe G12, G21, G23, G14, G16 |
| Phase 5 — putting it together (L33–L36) | Capablanca ch. 4 · Rozman ch. 15 checklist | Euwe G1, G6, G17 (defence), G8, G10, G11 (conversion) |

## 7. Checking progress — when the student asks

- "How am I doing?" → re-run the profile pipeline (`94`) on the games played since the last
  check, compare with §1, update `93`/`90`, name the one thing that moved and the one that
  did not.
- A single game anytime → `analyze_game.py --last --depth 14` → 2–3 costliest moments →
  each tied to a concept → one drill.
- No scheduled checkpoints: progress is reviewed when the student wants a look, never as a test.

## 8. If the student asks for a plan

**The plan is the fundamentals course — `96` in order.** A developing player needs the method
(CCA, forks, the basic endgames, opening principles, strategy), not a dossier of their own
mistakes. Every one of the 36 lessons stays in the course; the order is the teaching plan.

What the player's profile may change is **emphasis, never the spine**:

- a phase the student is already strong in gets a lighter pass — every lesson still gets its
  concept, teach-back and a retrieval later, but its practice set is short (2–3 hard
  positions);
- the lessons whose habit the profile flags get **more** reps: a bigger practice set, more
  deck entries, its positions in more warm-ups;
- the profile picks **one target metric** for the check after the block — not the lesson
  order.

**Practice is always themed.** The positions come from the lesson's own theme — official
Lichess Practice, the themed puzzle API, the book's exercises. A position from the student's
own games may be added as the *last one or two reps of that same themed set*; it is never the
lesson itself and never a mixed set of their blunders. A lesson built from a student's own
blunders teaches "I once got this wrong", not a pattern — the pattern comes from the theme
repeated. Every position goes into the deck, so the theme comes back at 1/3/7/21 days.

Rhythm, only if the student asks for one: 2–3 sessions a week, 45–60 min; one 15+10 game and
its review; 10–15 puzzles of the current theme on the days in between. Say plainly it is
optional; never present a week-by-week deadline table, never say "you're behind". A gap
between sessions is not a loss — the next chat opens with `deck.py due` wherever it is. If
the student asks to slow down, shorten or stop, that is the answer, not a problem to solve.

## 9. Pace and exceptions

- One chat = one lesson (`SKILL.md`, Procedure 4). A lesson is `done` only after the
  teach-back and a clean retrieval later; otherwise `review`.
- If the student has < 30 min: warm-up + concept + 3 positions, then stop — log `doing`.
- If a lesson is already solid (e.g. endgames), do the teach-back + 2 hard positions and mark
  it `done` in 15 min; spend the saved time on the weak phase.
- If the student asks a side question, answer it and come back; if it is another theme, put
  it in the queue for its own lesson.
- No lesson is ever skipped because "we should be further".

## 10. What this guide does not do

- No opening theory beyond L22–L24, no new openings, no repertoire expansion.
- No blitz as practice; no puzzle marathons without naming motifs.
- No engine dumps at depth 25; no numbered "fix list".
- No reading-list bloat: the learning books + the Euwe games + the Chernev games are the
  core; `99-library-gaps.md` is the shelf for later.

## 11. Where it is tracked

`97-progress.md`: lesson status, lesson record, Euwe error-class tally, Euwe strand, progress
notes, benchmarks. The review queue itself is `references/deck.json` (`deck.py stats`).

## 12. How a session runs (the short version)

Warm-up (2 queue positions) → concept (one idea, 3–5 min, cited) → 2–3 worked examples (one
from the Euwe line, guess-the-move) → 6–8 practice positions of ONE theme, 2–4 moves deep →
teach-back → debrief + log + schedule the reviews. Never mix themes; never a one-move quiz
with no concept; never a "fix list".
