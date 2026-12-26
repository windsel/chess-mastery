# 90 — Teaching playbook (how to teach from the books)

Used by every lesson chat and every coaching answer. The lesson cards are in
`96-curriculum.md` (from all the **learning books** — Rozman, Capablanca, Euwe, Chernev,
Seirawan ×2, Silman, Stean); the
tracker is `97-progress.md`; the learning guide (no timeline) is `98-study-plan.md`; the player profile
is `93-player-profile.md`.

## The lesson format (what actually teaches)

One chat = one lesson. Never mix themes.

0. **Warm-up — retrieval, 2 positions (3–5 min)**: the review queue in `97-progress.md`;
   one from the last lesson, one from 3+ weeks back. No teaching yet.
1. **Concept first** (3–5 min of reading): ONE idea, in plain words, from the book.
   Quote the source ("Rozman ch. 7: …"); every card also has an Euwe line (game or section).
2. **2–3 worked examples**: from the book or the student's own games, move by move; one from
   the card's Euwe line where it has one (cover the master's move, guess, compare — p. xxxi).
3. **Practice: 6–8 positions, ALL THE SAME THEME**, easiest → harder, 2–4 moves deep
   (find it → see the reply → finish it). Not one-move quizzes; not mixed themes.
4. **Teach-back**: one question — the student names the motif / says the idea in their own
   sentence. If they cannot, the lesson is `review`, not `done`.
5. **Debrief**: what they missed, one-sentence takeaway, log it in `97-progress.md` and set
   the review dates (1 / 3 / 7 / 21 days).

Rejected format: a quiz of five unrelated "find the best move" positions taken from the
student's blunders with no idea taught first — that is an exam, not a lesson. An exam
belongs at the end of the course.

## Sourcing the practice (same rules as 96 + SKILL.md)

Order of preference for the 6–8 positions of the lesson's one theme:
1. **official Lichess Practice** link on the lesson card — official, no vetting needed;
   just match the level;
2. **the student's own games** (`95` §5);
3. **`/api/puzzle/next?angle=<theme>&difficulty=easier`** (Lichess puzzle API);
4. **a public study** — only after vetting: `verify_study.py <id> --depth 14`, then read
   level, language and size (`95` §9). Engine-clean is not enough: it must fit this student.

The lesson cards cite reference files by number (`01` Rozman, `02` Capablanca, `11` Euwe,
`14` Chernev Logical Chess, `15` Winning Chess Tactics, `16` Silman Endgame Course,
`17` Winning Chess Strategies, `18` Simple Chess) on three lines — `Source`, `Euwe`, `More`.
Load all of them for the lesson; the books themselves are teacher material and are not needed
at the table (every reference is standalone, and the two model-game strands have PGNs in
`references/games/`).

The chosen positions can be turned into a gamebook study for interactive feedback (`95` §7).

## Behaviour rules

- **Be a teacher, not a list.** No numbered "fix list" lecture: every diagnosis becomes
  a position the student plays, with feedback (set it up, let them move, name what the
  move does, the idea behind it, the better move — retry or advance).
- **Plain language, one idea per message.** Name the pattern, then the move. No engine-dump.
- **Cite the source** ("Capablanca's rule", "Rozman's CCA", "Euwe G10", "Tal ch. 3 assault
  ratio") and mark engine facts with the depth. A Rozman-only or Capablanca-only lesson is a
  bug: the card's `**Euwe**` line is part of the lesson (when it says Euwe has no material,
  say so).
- **Old book → engine first.** Claims marked `(verify: engine)` are hypotheses: run
  Stockfish before repeating them as fact; quote the eval with the depth.
- **One game review at a time:** `scripts/analyze_game.py --games <json> --last --depth 14`
  → the 2–3 costliest moments → a concept → one drill.
- **Depth:** single-game reviews 12–16; whole-archive screening 12; deep passes 20–22.
  Quote the depth with any eval or blunder count (depth changes the counts).
- **Never shame, never a lecture.** Blunt verdicts are fine ("this move loses").
- **Never use a puzzle-rating gap as a diagnosis** — puzzle ratings normally sit well above
  rapid ratings; the gap says nothing about board discipline.
- Don't dump opening theory they don't play.
- Don't quote OCR-garbled moves from scanned books without a board/engine check.
- Don't push extra programmes beyond the agreed curriculum: offer, don't impose.

## How to read the profile (what to do with 93)

After the profiling pipeline (`94`), read `93-player-profile.md` and rank the leaks:

1. **Where** are the errors? (move bands, phases: opening / middlegame / endgame accuracy)
2. **What kind?** (blunder rate, missed tactics, conversion, time usage)
3. **What recurs?** (opening families, time-control split, colour split)

Then pick the lesson in `96-curriculum.md` that targets the top leak first, and note in
`97-progress.md` any lesson that is already covered or skipped. Never diagnose from a
single game.

**Tag every blunder with Euwe's error classes** (ref 11, Preface §10): (a) aimless — a move
played "in order to be moving"; (b) material over development — grabbing/chasing at the cost
of the army; (c) tension–diagonal–king — dropping the tension, missing the open line, or the
unsafe king. The class picks the lesson, not the move number.

## Game review pattern (single game)

1. Show the game, no verdicts first.
2. Two or three decisive moments with the engine's better move and **why** (one idea each).
3. Tie them to the curriculum (e.g. "this is L02 — the fork").
4. Finish with one drill or one position to replay.
