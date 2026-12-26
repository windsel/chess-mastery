# 96 — Curriculum template (Rozman + Capablanca + Euwe)

**This is a template for one player's course.** The 36-lesson ladder below is written for a
roughly 800–1300 player. The order is the course: fundamentals first, tactics before
strategy, each phase building on the last. After profiling, tune **emphasis, not the spine**
(`98` §8): a phase the player is already strong in gets a lighter pass (short practice sets,
still with the teach-back and a retrieval later); the lessons behind the player's recurring
errors get more reps (bigger practice sets, more deck entries). For a much stronger player
the books themselves change (see `99-library-gaps.md`), but a developing player does not skip
the method. The study rhythm that carries the course is `98-study-plan.md` — no timeline.

One chat = one lesson. Read `93-player-profile.md` (the player's numbers, if built),
`90-teaching-playbook.md` (how to teach), this file (the lesson), the book references it
cites, and `97-progress.md` (where the student is). Then design that single lesson.

## The learning books — what each is for

All of them are **the teacher's material** (the student is not assigned reading).

| Book | Ref | What it gives the course |
|---|---|---|
| Rozman, *How to Win at Chess* (2023) | `01` | the ladder (3-piece mates → tactics → strategy), CCA, the training order, plain modern language |
| Capablanca, *Chess Fundamentals* (1921) | `02` | the classical principles and decision rules, the endgame method, the exercise style ("positions without the moves") |
| Euwe & Meiden, *Chess Master vs Chess Amateur* (1963) | `11` | the amateur's actual errors and the master's punishment; 25 model games = the "guess-the-move" laboratory and the error-classification scheme |
| Chernev, *Logical Chess: Move by Move* (1957) | `14` | 33 complete games with every move explained (quiet moves included); the model-game strand and the "why is this move played?" habit |
| Seirawan & Silman, *Winning Chess Tactics* (1994) | `15` | the motif workbook: one motif per chapter, tactics explained + exercises — the drill supply for L1–L10 |
| Silman, *Silman's Complete Endgame Course* (2007) | `16` | the endgames, graded by rating band; read the whole map, teach only the student's band — L11–L18 |
| Seirawan & Silman, *Winning Chess Strategies* (1994) | `17` | strategy by named principles in plain language, one chapter per strategy lesson — L25–L32 |
| Stean, *Simple Chess* (1978) | `18` | the short positional classic: outposts, weak pawns, open/half-open files, colour complexes, space — L18, L19, L25–L32, L35 |

Every lesson card names its Rozman/Capablanca source on the `**Source**` line, its Euwe
material on the `**Euwe**` line, and the added books on the `**More**` line (game numbers
G1–G25 = the 25 games in `11`; `LC` = Logical Chess game, `WCT` = Winning Chess Tactics
chapter, `SEC` = Silman part/section, `WCS` = Winning Chess Strategies chapter, `SC` = Simple
Chess chapter). Where a book has no material for that theme the card says so rather than
silently dropping it.

**Reading a card:** each line names the reference file to load — `01` Rozman, `02` Capablanca,
`11` Euwe, `14` Chernev *Logical Chess*, `15` *Winning Chess Tactics*, `16` Silman *Complete
Endgame Course*, `17` *Winning Chess Strategies*, `18` *Simple Chess*. `Source` = the main
line (Rozman/Capablanca), `Euwe` = the Euwe game/section, `More` = the five added books.
Pages/chapters are provenance only (you do not need the printed book). Game scores for the
strands are in `references/games/` (`euwe-master-vs-amateur.pgn`, `logical-chess-33-games.pgn`).
The Euwe strand below is how Euwe's games are worked into the course.

## The lesson format

0. **Warm-up — retrieval, 2 positions (3–5 min)** — from the deck (`scripts/deck.py due`):
   one from the last lesson, one older. No teaching yet; the student solves, you correct,
   write `deck.py result <id> pass|fail`. This is the spaced-retrieval slot (`98` §5).
1. **Concept first** — 3–5 min of reading: ONE idea, in plain words, from the book (quote the
   source: "Rozman ch. 7: …"). No theory dump.
2. **2–3 worked examples** — from the book or the student's own games, move by move; one from
   the card's Euwe line where it has one (cover the master's move, guess, compare).
3. **Practice — 6 to 8 positions, ALL THE SAME THEME**, graded easiest → harder, ideally **2–4
   moves deep** (find it → see the reply → finish it). Not one-move quizzes. Not mixed themes.
   Sources: the card's **Lichess practice** link (official lesson), the themed puzzle API
   (`/api/puzzle/next?angle=<theme>`), the book's exercises, or a vetted public study — see
   `SKILL.md` → "How a lesson is built" and `95` §9. **Every position goes into the deck**
   (`deck.py add`: FEN, solution line, motif, source) so the same theme returns as review.
   Immediate right/wrong feedback; a miss drops to an easier position of the same theme and a
   retry. A position from the student's own games is allowed only as the last one or two reps
   of the *same themed set* — never the lesson itself, never a mixed "your blunders" quiz.
4. **Teach-back** — one question: the student names the motif / says the idea in their own
   sentence. If they cannot, the lesson is `review`, not `done` (`97-progress.md`).
5. **Debrief** — what the student missed, one-sentence takeaway, log it in `97-progress.md`
   (warm-up score, practice score, missed deck ids, teach-back words, Euwe class) and the
   deck sets the review dates (1 / 3 / 7 / 21 days).

**Ask before you tell — at every step, not just puzzles.** Before an idea is explained or an
answer revealed, ask ONE question and let the student commit: "what forcing moves do you
see?", "what does the last move threaten?", "what are your two candidates?", "what does this
move do?" Then correct — never answer your own question. It is Euwe's cover-the-move drill
applied to the whole lesson: the student remembers what they worked out themselves, and the
teacher hears which step broke instead of only a wrong move.

Rejected format: a quiz of five unrelated "find the best move" positions from the
student's blunders with no idea taught (= exam, not lesson), and single-move puzzles. An
exam comes at the end.

## Course map (36 lessons, 5 phases)

| # | Lesson | Sources (01 Rozman · 02 Capablanca · 11 Euwe — plus the More line in each card) |
|---|---|---|
| **Phase 1 — Tactics & patterns** | | |
| 1 | CCA: checks, captures, attacks — the scan before every move | Rozman ch. 14, ch. 7; Euwe §19–20, G1, G19 |
| 2 | The fork (incl. family fork; fork with check) | Rozman ch. 7, 14; Euwe G3 |
| 3 | The pin (absolute / relative; piling up) | Rozman ch. 7; Euwe G3 |
| 4 | The skewer | Rozman ch. 7; Euwe G7 |
| 5 | Discovered attack & discovered check | Rozman ch. 7, 14; Euwe G7 |
| 6 | Removing the defender | Rozman ch. 14; Euwe G10, G19 |
| 7 | Deflection & attraction (sacrifices) | Rozman ch. 14; Euwe G19, G24 |
| 8 | Zwischenzug (the in-between move) | Rozman ch. 14; Euwe G14 |
| 9 | The four defences — how to meet a threat | Rozman ch. 7; Euwe G1, G6, G17 |
| 10 | Mating patterns: back-rank, smothered, batteries, mate in 2–3 | Rozman ch. 5; Euwe G1, G2, G16, G24 |
| **Phase 2 — Endgame foundations** | | |
| 11 | The three must-know mates: ladder, K+Q, K+R | Rozman ch. 4; Euwe G1, G4, G24 |
| 12 | Draws: stalemate, repetition, insufficient material, 50-move | Rozman ch. 6; Euwe G3, G6 |
| 13 | K+P: the square rule | Rozman ch. 13; Euwe G25 |
| 14 | K+P: opposition | Rozman ch. 13, Capablanca ch. 2; Euwe G25 |
| 15 | The free pawn; one pawn holds two | Capablanca ch. 2; Euwe G9 |
| 16 | Passed pawns, counting & races | Capablanca ch. 2, Rozman ch. 13; Euwe G21, G25 |
| 17 | Rook endings: rook behind the passer, cutting off, Philidor | Rozman ch. 13, Capablanca ch. 2 & 5; Euwe G25 |
| 18 | Bishop vs knight; same- and opposite-coloured bishops | Rozman ch. 13, Capablanca ch. 2; Euwe G15, G21 |
| **Phase 3 — Opening principles** | | |
| 19 | The three principles: centre → develop → castle → connect rooks | Rozman ch. 2, Capablanca ch. 1; Euwe §16, G8, G10 |
| 20 | Opening don'ts & traps (piece twice, early queen, Scholar's/Fool's, pawn-grabbing) | Rozman ch. 1–2, 12; Capablanca ch. 1; Euwe G1, G4, G7, G8, G15, G19, G22 |
| 21 | Black: same ideas one tempo down; the three opening families | Rozman ch. 3; Euwe G7, G13, G14 |
| 22 | The Italian Game — plans (White) | Rozman ch. 10, Capablanca ch. 6 §32; Euwe G5, G10, G25 |
| 23 | The Caro-Kann — plans (Black) | Rozman ch. 11; Euwe G6, G21, G22, G23 |
| 24 | Building the repertoire: one answer to every first move | Rozman ch. 9–11; Euwe §10, G13, G14 |
| **Phase 4 — Middlegame strategy** | | |
| 25 | Weakness: what is undefended, holes, outposts | Rozman ch. 8, Capablanca ch. 6; Euwe G3, G12, G21 |
| 26 | Space & mobility | Rozman ch. 8; Euwe G11, G14 |
| 27 | Open / closed positions; bishop vs knight in the middlegame | Rozman ch. 8, 15; Euwe G15, G21 |
| 28 | Pawn structure: islands, isolated, doubled, backward, chains | Rozman ch. 15; Euwe G9, G14, G21, G23 |
| 29 | Good rooks: open file, 7th rank, rook lift; outposts | Rozman ch. 15; Euwe G1, G13, G25 |
| 30 | The trade table — when to trade and when not | Rozman ch. 15; Euwe G10, G19, G25 |
| 31 | Initiative & threats | Capablanca ch. 4; Euwe §24–25, G12, G23 |
| 32 | Planning: two weaknesses, playing on both wings | Capablanca ch. 5–6; Euwe G14, G16, G23 |
| **Phase 5 — Putting it together** | | |
| 33 | Conversion: playing when you are ahead | Capablanca ch. 4–5, Rozman ch. 15; Euwe G8, G10, G11, G19 |
| 34 | Defence: meeting threats, the initiative | Rozman ch. 7, Capablanca ch. 4; Euwe G1, G6, G7, G12, G17 |
| 35 | The move-by-move checklist | Rozman ch. 15 (p. 319–325); Euwe §2–4, §8, G15 |
| 36 | EXAM — five positions from the student's own games | profile + games; Euwe §10 + error classes |

---

## The Euwe strand — his 25 model games worked into the course

Euwe's games are not a separate reading list: they are the error laboratory for the lessons.
Read them the way Euwe tells you to (p. xxix–xxxi): first pass for the moves and the reasons,
second pass for the variations; **cover the master's move, guess it, then compare** — that is
the "guess the move" drill (`98` §4). Take the twelve core ones in the order below at
whatever pace suits; the other 13 are reference. The game scores live in
`references/games/euwe-master-vs-amateur.pgn` (`Euwe G1` … `G25`); `11` is the commentary.

| Game | Phase | Anchors lessons | Why it earns its place |
|---|---|---|---|
| G1 | 1 | L10, L20, L34 | 5...Bxf4! mating pattern tracked from move 5; 7.Bd4! the saving move; 4.g3 leaves holes |
| G2 | 1 | L10, L20 | Damiano 2...f6 refuted; Qh5+/Qxh8 — the rule broken with proof |
| G3 | 1 | L2, L20, L25 | holes h3/f3; 21...Nd2+ fork; the "beginner" type |
| G7 | 1 | L4, L20, L21 | 2.Qh5 queen raid; windmill after 23...Qxg2+; the developing refutation |
| G10 | 1 | L6, L20, L22, L33, L34 | 3...h6 tempo; 5.c3!; 23.Ng6+!; open lines |
| G11 | 1 | L19, L33 | Morphy's method — development over material; 21.Nf7# |
| G13 | 3 | L20–L21, L29 | anti-fianchetto recipe: centre first, 12.h5, 15.Rxh8+! |
| G15 | 2–3 | L18, L20, L27, L35 | tempo taxonomy; knight vs bad bishop |
| G19 | 3 | L7, L20, L30, L34 | Bxh7+ conditions; castling into an attack; "pieces count only when active" |
| G23 | 3–4 | L24, L28, L31–L32 | accumulation of force; 6...f6 rated "mechanical" |
| G24 | 1 | L7, L10 | 6.Nxf7! drags the king out; open lines |
| G25 | 2 | L12–L18, L22, L30 | the R+P ending module; Giuoco Piano; simplifying into a lost ending |

Reading schedule by phase: **Phase 1** — the introduction (p. ix–xxxi) and G1, G2, G3, G7, G10,
G11; **Phase 2** — G25, G15; **Phase 3** — G13, G19, G22, G23; **Phase 4** — G12, G16, G21, G23;
**Phase 5** — G1, G6, G17 (defence) and G8, G10, G11 (conversion). Every game noted in
`97-progress.md` under the Euwe strand.

### Euwe's error classes — the diagnostic tag to give every blunder

Euwe's three amateur types (§10, p. xiii) and the catalogue in `11` give the student a simple
label for their own errors: **(a) aimless** (a move played "in order to be moving"), **(b)
material over development** (grabbing/chasing at the cost of the army), **(c) tension–diagonal–
king** (dropping the tension, missing the open line, or the unsafe king). Tag blunders a/b/c in
review — the class tells the lesson, not the move number.

## Phase 1 — Tactics & patterns

### L01 — CCA: checks, captures, attacks
- **Source** `01` Rozman ch. 14 (p. 252–265), ch. 7 (p. 113–128).
- **Euwe** `11` Euwe §19–20 — "tactics must take precedence" the moment pieces touch; §24 — the master sums *all* the pressure, the amateur answers only the last threat. G1 (5...Bxf4! hidden in a quiet position) and G19 (8...O-O?? 10.Bxh7+).
- **More** `14` LC #1 (principle-deletion demo, p12–13); `17` WCS ch.3; `15` WCT ch.1 (Rules of Recognition), ch.2.
- **Idea** On every move run the same scan on both sides: **C**hecks → **C**aptures → **A**ttacks.
  Forcing moves limit his replies — that is what makes calculation possible.
- **Teach** "Seeing ≠ attacking": an attack is a piece you could win (undefended, or attacked
  by something cheaper). When several checks exist, start with the one leaving the fewest
  replies ("most forcing").
- **Examples** a position with 2–3 checks (choose one; say why); the same scan for the
  opponent's side ("what does his last move threaten?").
- **Pitfalls** scanning only your own moves; calling a defended-piece barge an "attack".
- **Practice** 6–8 positions whose solution starts with a forcing move found by the scan;
  include 3 that punish a missed opponent threat.
- **Mastered when** in a random middlegame position the student lists the candidate checks/captures
  in under a minute.
- **Profile link** use the profile: if errors cluster in the 10–30 move band, or the blunder
rate spikes right after an opponent blunder, CCA on the reply addresses both.

### L02 — The fork
- **Source** `01` Rozman ch. 7 (p. 120–123), ch. 14.
- **Euwe** `11` G3 — 21...Nd2+ forks; before playing a fork ask where the attacked piece goes (§8, p. xii).
- **More** `14` LC #21, #25; `15` WCT ch.2 (tests 9–16).
- **Idea** One piece attacks two targets → the opponent saves only one. Strongest as a check or a
  knight fork; "family fork" = king + queen + rook.
- **Teach** before playing it: where can the attacked piece go; is the second target defended?
- **Examples** a knight fork with check (e.g. 9.Nd6+ — knight hits king e8 and bishop f5),
  a fork on king + queen (15.Nf6+ → Nxd7), and a failed fork (a knight check that the king
  simply attacks and wins).
- **Practice** 6–8 fork puzzles graded (Lichess theme `fork`), 2–4 moves deep.
- **Lichess practice** The Fork — https://lichess.org/practice/fundamental-tactics/practicestnamthefork/Qj281y1p

### L03 — The pin
- **Source** `01` Rozman ch. 7 (p. 124).
- **Euwe** `11` G3 — 4...Bb4 pins Nc3 to the king: 5.a3 Bxc3 6.dxc3 leaves doubled c-pawns and holes (p.17).
- **More** `14` LC #2, #16 (pin rules p45, p97, p210); `15` WCT ch.3 (tests 20–33).
- **Idea** An absolute pin (to king) cannot legally move; a relative pin (to Q/R) can, but
  loses material. Pile up on the pinned piece with a pawn/knight/etc.
- **Teach** a pinned piece is not defending; blocking can pin yourself; how to escape a pin.
- **Practice** 6 positions: find the pin, then pile up; and 2 where the pin is fake.
- **Mastered when** the student names the pinned piece and the piece that pins it before moving.
- **Lichess practice** The Pin — https://lichess.org/practice/fundamental-tactics/practicestnamthepin/9ogFv8Ac

### L04 — The skewer
- **Source** `01` Rozman ch. 7.
- **Euwe** `11` No skewer section — G7's windmill after 23...Qxg2+ shows the same idea: repeated discovered checks that win material (p.62).
- **More** `14` LC p41, p26 (functional equivalents); `15` WCT ch.4 (tests 34–36).
- **Idea** Attack the bigger piece in front; when it moves, take the one behind — usually a
  check with queen or rook on a line.
- **Practice** 6 skewer puzzles; contrast with the pin ("pin attacks the front piece, skewer
  attacks the back").
- **Mastered when** the student tells pin from skewer correctly in 5 random positions.
- **Lichess practice** The Skewer — https://lichess.org/practice/fundamental-tactics/practicestnamtheskewer/tuoBxVE5

### L05 — Discovered attack & discovered check
- **Source** `01` Rozman ch. 7, ch. 14 (p. 261 — 1.d5+ Milner-Barry).
- **Euwe** `11` G7 — the windmill is a discovered-check battery; Euwe's rule: open lines favour the side with the attack (p.110).
- **More** `14` LC p83, p246; `15` WCT ch.2 Diag 1–9, ch.11, ch.10.
- **Idea** mover and the piece behind it each make a threat; a discovered check is the most
  forcing (every reply is a king move).
- **Practice** 6 positions: the move is not the one that captures — it is the one that moves
  out of the way.
- **Mastered when** the student spots a discovered check where the moved piece also attacks.
- **Lichess practice** Discovered Attacks — https://lichess.org/practice/fundamental-tactics/practicestnamdiscoveredattacks/MnsJEWnI · Double Check — https://lichess.org/practice/fundamental-tactics/practicestnamdoublecheck/RUQASaZm

### L06 — Removing the defender
- **Source** `01` Rozman ch. 14 (p. 258–259), ch. 5 (p. 92–93 Rxf5 sac).
- **Euwe** `11` G10 — 23.Ng6+! forces the exchange of Black's best defensive bishop; G19 — 9.e5 drives the defender off f6 (p.216–217).
- **More** `14` LC p46, p52, p145, p222; `17` WCS ch.7; `15` WCT ch.6 (tests 57–61).
- **Idea** the mating/winning square has one guard — attack the guard, deflect it, take it.
- **Practice** 6 positions; include one from the student's games if found.
- **Mastered when** after a failed mate the student asks "who defends the square?".
- **Lichess practice** Undermining — https://lichess.org/practice/advanced-tactics/practicestnamundermining/udx042D6 · Overloaded Pieces — https://lichess.org/practice/fundamental-tactics/practicestnamoverloadedpieces/o734CNqp

### L07 — Deflection & attraction
- **Source** `01` Rozman ch. 14 (p. 262–264).
- **Euwe** `11` G19 — the Bxh7+ sacrifice, conditions listed at p.216–217; G24 — 6.Nxf7! drags the king out (p.280).
- **More** `14` LC p78, p147; `17` WCS ch.7; `15` WCT ch.6, ch.9.
- **Idea** give material to drag a defender off the line (deflection) or onto a square
  (attraction) — sacrifice builds the mate.
- **Practice** 5–6 sacrifice puzzles; always "what is the queen's square after it goes?".
- **Mastered when** the student sees that a sac works because the defender is overloaded.
- **Lichess practice** Deflection — https://lichess.org/practice/advanced-tactics/practicestnamdeflection/kdKpaYLW · Attraction — https://lichess.org/practice/advanced-tactics/practicestnamattraction/jOZejFWk

### L08 — Zwischenzug
- **Source** `01` Rozman ch. 14 (p. 259–260).
- **Euwe** `11` G14 — "step-check" (p.154): improve the queen with checks before anything else — the in-between habit in Euwe's words.
- **More** `14` LC #27 (p196), p83; `15` WCT ch.12 (Diag 110–111).
- **Idea** a forcing in-between move before the expected recapture (check or big threat).
- **Practice** 5 positions where the obvious recapture is wrong.
- **Mastered when** the student asks "is there a check/capture first?" before recapturing.
- **Lichess practice** Zwischenzug — https://lichess.org/practice/fundamental-tactics/practicestnamzwischenzug/ITWY4GN2

### L09 — The four defences
- **Source** `01` Rozman ch. 7 (p. 119).
- **Euwe** `11` G1 — 7.Bd4! saves the piece; G6 — 10.c4! makes the b2 flight square; G17 — 16.Rc4! holds; "always look for the one saving move".
- **More** `14` LC p34, p199 (counter-pin); `15` WCT ch.5, ch.6, ch.13.
- **Idea** when a piece is attacked: 1 move it (with a threat) → 2 capture the attacker → 3
  protect it → 4 block (best when the blocker attacks).
- **Teach** a defended piece attacked by a cheaper piece is in trouble; "attacking" an equal
  piece that attacks back is only a trade.
- **Practice** 6 positions: is the piece really lost? find the only defence.
- **Mastered when** the student stops grabbing and checks the four defences in order.
- **Lichess practice** Desperado — https://lichess.org/practice/advanced-tactics/practicestnamdesperado/0YcGiH4Y (advanced; optional)

### L10 — Mating patterns
- **Source** `01` Rozman ch. 5 (p. 83–98).
- **Euwe** `11` G1 — the Q×g3 mating pattern tracked from move 5; G2 — Qh5+/Qxh8; G16 — three mating plans (A/B/C, p.172); G24 — king dragged to f7.
- **More** `14` LC #3, #7, #14; `17` WCS ch.9; `15` WCT ch.5 (Diag 47–49, 55–65, 78).
- **Idea** solo acts (back-rank, queen diagonal, smothered) and two-piece mates (batteries: Q+B,
  Q+R; Q+N converges from two angles). Make **luft** (h3/h6) to avoid back-rank.
- **Teach** method for mate in 2–3: "if I had two or three moves in a row, where would the
  queen go?" then pick the most forcing route.
- **Practice** 6–8 mate-in-2/3 puzzles (theme `mateIn2`), plus 2 back-rank defences.
- **Mastered when** the student spots back-rank mate and makes luft before it happens.
- **Lichess practice** Checkmate Patterns I — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsi/fE4k21MW · II — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsii/8yadFPpU · III — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsiii/PDkQDt6u · IV — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsiv/96Lij7wH · Piece Checkmates II — https://lichess.org/practice/checkmates/practicestnampiececheckmatesii/Rg2cMBZ6

## Phase 2 — Endgame foundations

### L11 — The three must-know mates
- **Source** `01` Rozman ch. 4 (p. 68–81).
- **Euwe** `11` G1 (8...Qxg3#) and G4 (26...Bb2#) are Euwe's finished mating pictures; G24 — 18.Bd6+ and the king cannot get back.
- **More** `16` SEC Part One p.3–19 (Staircase, Box); `14` LC #2, #24; `15` WCT ch.5 (Diag 62, 49, 47/59).
- **Idea** ladder (two heavy pieces, alternate checking/cutting), K+Q (knight opposition,
  copycat, never check until the last), K+R (own king takes opposition; rook cuts a file).
- **Practice** play them out vs the computer: 3 games each from random start (Lichess practice:
  lichess.org/practice → checkmates).
- **Mastered when** the student mates the computer in all three without a hint.
- **Lichess practice** Piece Checkmates I — https://lichess.org/practice/checkmates/practicestnampiececheckmatesi/BJy6fEDf · Knight & Bishop Mate — https://lichess.org/practice/checkmates/practicestnamknightandbishopmate/ByhlXnmM

### L12 — Draws
- **Source** `01` Rozman ch. 6 (p. 100–112).
- **Euwe** `11` G3 p.26 — resign a dead position and get on with the next game; G6 p.61 — but never resign 1–2 pawns down without counterchances.
- **More** `16` SEC p.20–23, 45–47, 112–120; `17` WCS p.56; `15` WCT ch.5 (stalemate, perpetual), ch.13.
- **Idea** stalemate is the main self-inflicted draw: count the enemy king's moves before any
  capture; check for perpetual before grabbing.
- **Practice** 4 positions: draw by stalemate/perpetual, 2: win avoiding stalemate.
- **Mastered when** the student never stalemates in the drills.
- **Lichess practice** Underpromotion — https://lichess.org/practice/advanced-tactics/practicestnamunderpromotion/49fDW0wP (advanced; optional)

### L13 — K+P: the square rule
- **Source** `01` Rozman ch. 13 (p. 236–237).
- **Euwe** `11` G25 — the king off the pawns and the race (p.303–304).
- **More** `16` SEC p.106–107, 215–218; `15` WCT ch.8 (Diag 87, test 73).
- **Idea** draw the square from pawn to promotion: the defending king inside it and to move
  catches the pawn.
- **Practice** 6 races, both colours.
- **Mastered when** the student says the count before running.
- **Lichess practice** Key Squares — https://lichess.org/practice/pawn-endgames/practicestnamkeysquares/xebrDvFe

### L14 — K+P: opposition
- **Source** `01` Rozman ch. 13; `02` Capablanca ch. 2 (p. 14–16).
- **Euwe** `11` G25 — "lose a tempo deliberately" to hand back the zugzwang; "the King must get in front of his Pawns" (p.303–304).
- **More** `16` SEC p.42–45, 57–60, 92–95, 170–176; `15` WCT ch.13 (Diag 118).
- **Idea** kings on the same line, even count of squares between → the player to move owns
  the opposition; king in front of the pawn with one square between; rook-pawn corner draw.
- **Practice** 6 K+P positions win/draw.
- **Mastered when** the student wins K+P vs K with the king in front.
- **Lichess practice** Opposition — https://lichess.org/practice/pawn-endgames/practicestnamopposition/A4ujYOer

### L15 — The free pawn; one pawn holds two
- **Source** `02` Capablanca ch. 2 (p. 12–13).
- **Euwe** `11` G9 — 3.c5 4.b4 5.Qa4+ 6.Qa3: a pawn pushed without support, then tempi spent defending it (p.92–95).
- **More** `16` SEC p.67–69, 167–169; `15` WCT ch.8 (Diag 87–89, tests 71–72).
- **Idea** advance the pawn with no enemy pawn in front; don't let one enemy pawn hold two
  (1.a4? a5! draws); the centre pawn makes the passed pawn when 3+ pawns are opposed.
- **Practice** 6 small pawn positions.

### L16 — Passed pawns, counting & races
- **Source** `02` Capablanca ch. 2 (p. 13–14), `01` Rozman ch. 13 (p. 236–241).
- **Euwe** `11` G21 — the endgame plan is made before the middlegame ends (p.240–242); G25 — the outside passer drags the king.
- **More** `16` SEC p.107–111, 215–222; `14` LC #30–32; `15` WCT ch.8, test 72.
- **Idea** count king-arrival first, then pawn-arrival; the first queen takes the second;
  the outside passer drags the king; two weaknesses cannot both be covered.
- **Practice** 5–6 counting positions.
- **Lichess practice** 7th-Rank Rook Pawn (pawn endgames) — https://lichess.org/practice/pawn-endgames/practicestnam7thrankrookpawn/pt20yRkT

### L17 — Rook endings
- **Source** `01` Rozman ch. 13 (p. 245–247), `02` Capablanca ch. 2, 5.
- **Euwe** `11` G25 — the full R+P lesson: flight square, side checks, losing a tempo, king in front of the pawns (p.303–304).
- **More** `16` SEC Lucena p.121–125, Philidor p.126–131; `14` LC #32; `15` WCT ch.7 (seventh rank), ch.13 (test 90/91).
- **Idea** cut the king off; rook behind the passer; the forcing rook check before the pawn
  push; Philidor (rook to the 6th, back-rank checks).
- **Practice** 4 R+P v R positions (win + draw side).
- **Mastered when** the student puts the rook behind the passed pawn unprompted.
- **Lichess practice** 7th-Rank Rook Pawn & Passive Rook vs Rook — https://lichess.org/practice/rook-endgames/practicestnam7thrankrookpawn/MkDViieT · Basic Rook Endgames — https://lichess.org/practice/rook-endgames/practicestnambasicrookendgames/pqUSUw8Y · Intermediate Rook Endings — https://lichess.org/practice/rook-endgames/practicestnamintermediaterookendings/heQDnvq7 · Practical Rook Endings — https://lichess.org/practice/rook-endgames/practicestnampracticalrookendings/wS23j5Tm

### L18 — Bishop vs knight; bishop endings
- **Source** `01` Rozman ch. 13, `02` Capablanca ch. 2 (p. 16–19).
- **Euwe** `11` G15 — the knight beats the bad bishop (p.169–170); G21 — the bishop locked by its own pawns, and the strong square (p.240–242).
- **More** `16` SEC p.112–120, 188–196; `18` SC ch.6; `14` LC #20, #26, #33; `15` WCT ch.13 (Diag 123–124), ch.7.
- **Idea** opposite-coloured bishops = draw even a pawn down (sac the bishop for the last
  pawn); same-coloured bishops: own pawns on the opposite colour, freeze his, wake the king;
  bishop better with pawns on both wings; knight in a locked block.
- **Practice** 5 endings: which minor to keep?
- **Lichess practice** Knight & Bishop Mate — https://lichess.org/practice/checkmates/practicestnamknightandbishopmate/ByhlXnmM

## Phase 3 — Opening principles

### L19 — The three principles
- **Source** `01` Rozman ch. 2; `02` Capablanca ch. 1 (p. 9–10).
- **Euwe** `11` §16 — rules are defaults, justified by analysis; G8 — a development edge converted to a pawn; G10 — 3...h6 is a lost tempo (p.110).
- **More** `14` LC #1, #24, p53; `18` SC ch.1; `17` WCS ch.4 (p.71); `15` WCT ch.3 (opening pins), Part 2 (Anderssen/Morphy).
- **Idea** Centre → Develop → Castle → connect rooks; golden moves list (e4/d4, Nc3/Nf3,
  Bc4/Bf4, O-O, Qd2, Rad1, Rfe1); king's safety first.
- **Practice** 4 openings — the student plays the first 8 moves with the principle explained; then
  review each move against the principle.
- **Mastered when** after 8 moves the student has castled, both knights out, both bishops out, no piece
  moved twice.

### L20 — Opening don'ts & traps
- **Source** `01` Rozman ch. 1–2 (Scholar's/Fool's mate), ch. 12 (Englund / blackburne), `02` Capablanca ch. 1.
- **Euwe** `11` G1 (4.g3 → holes), G4 (3.Nc3 4.Na4??), G7 (2.Qh5, three queen moves), G8 (Nc3–e2–c1–b3), G15 (2...Qxd5), G19 (8...O-O??), G22 (6.Qg4 7.Qxg7).
- **More** `14` LC p31, p37–38, p199; `17` WCS (attack conditions p.177); `15` WCT ch.3 (test 1, Diag 20–21, 32), Part 2.
- **Idea** don't move a piece twice before move 8; don't bring the queen out early; no rook
  pawn moves instead of development; don't grab every offered pawn — run CCA first.
- **Practice** 4 positions: spy the trap before it bites (and see the Scholar's mate refutation).

### L21 — Black's side
- **Source** `01` Rozman ch. 3.
- **Euwe** `11` G7 — meet the premature attack with developing moves that cover the threat; G13/G14 — fianchetto without centre play; G10 — the 3...h6 tempo.
- **More** `14` LC #23; `18` SC ch.1, ch.5; `15` WCT Part 2 (Black-side models), ch.3.
- **Idea** same three principles one tempo down; three families — traditional (…e5/…d5),
  set-up (…g6/…Bg7/…d6), building-block (…c6+d5, …e6+d5).
- **Practice** 3 short Black openings to the 8-move point.
- **Mastered when** every black opening reaches a legal castled shape without help.

### L22 — The Italian Game (White opening)
- **Source** `01` Rozman ch. 10 (p. 152–181), `02` Capablanca ch. 6 §32 (the Ruy bind).
- **Euwe** `11` G10 — 3...h6 4.d4 exd4 5.c3! (a pawn for two tempi), 23.Ng6+!; G25 — the Giuoco Piano with the king left in the centre; G5 — 3.c3 d5! (Ponziani).
- **More** `14` LC #1, #2, #5 (Giuoco Piano); `15` WCT ch.3 (pin motif only).
- **Idea** 1.e4 e5 2.Nf3 Nc6 3.Bc4 — 3...Bc5 the Giuoco Piano: c3, d4, Nbd2, O-O and the
  plan on f4/f5 or d4-d5; the 4.b4 Evans gambit; the king-side space trade-off.
- **Practice** play 2 short games: Italian main line, one with the Evans.
- **Mastered when** the student explains the plan of both lines in a sentence each.

### L23 — The Caro-Kann (Black opening)
- **Source** `01` Rozman ch. 11 (p. 182–191).
- **Euwe** `11` No Caro game in Euwe: use the French cousins G6 (3.e5), G21 (bad bishop), G22 (play on two fronts), G23 (6.h4, 6...f6 mechanical) — same building-block structures.
- **More** `14` LC p61 (miniature as caution); `18` SC ch.5; `15` WCT ch.3 (the 3...Bg4 pin line).
- **Idea** 1.e4 c6 2.d4 d5 — vs 3.e5 (Advance) play ...c5, ...Nc6 or the ...Bf5 plan; vs
  3.Nc3 dxe4; vs the Exchange, normal development. The common line is the Advance
  Botvinnik-Carls (c3/Nc6/Nf3/Bg4).
- **Practice** the three White answers after 1.e4 c6 — 8 moves each.
- **Mastered when** the student says the plan against e5, Nc3, exd5.

### L24 — Building the repertoire
- **Source** `01` Rozman ch. 9–11.
- **Euwe** `11` §10 — the three amateur types tell you what to offer: a gambit to a materialist, a quiet plan to a tactician; G13/G14 — the anti-fianchetto recipe.
- **More** `14` LC p178, p229; `15` WCT Part 2 (develop, then attack).
- **Idea** one first move repeated (e4); one system per opponent's first move — Italian/Evans
  as White, Caro-Kann vs e4, a plan vs d4/Nf3/c4 as Black.
- **Practice** a one-page repertoire card from the student's own games; then test: 3 openings without help.

## Phase 4 — Middlegame strategy

### L25 — Weakness
- **Source** `01` Rozman ch. 8 (p. 130–134), `02` Capablanca ch. 6 (holes).
- **Euwe** `11` G3 — the h3/f3 holes after 4.g3; G21 — strong square/outpost and the base of the pawn chain (p.240–242); G12 — 12.Nd5! splits the camp.
- **More** `14` LC p18, p42, p116, p194; `17` WCS ch.7; `18` SC ch.3; `15` WCT ch.6 (overworked piece), ch.7, ch.13.
- **Idea** a weakness = piece/square defended 0–1 times; pawns guard only their own colour —
  the hole (f6-type); the square test: defenders, enemy pawns on the opposite colour.
- **Practice** 5 positions: find the weak square, put a piece there.

### L26 — Space & mobility
- **Source** `01` Rozman ch. 8 (p. 136–138).
- **Euwe** `11` G11 — "advantage in space and time"; G14 — 4...c5 is the wrong way to neutralize the centre (p.143–144).
- **More** `14` LC p182, p193; `17` WCS ch.8; `18` SC ch.7; `15` WCT ch.7 (battery, files; Kasparov–Andersson 13.h5).
- **Idea** space = squares you control in his half; more space = more mobility; trade the
  pieces that hold it, not the pawns; if you lack space trade pieces and push pawn breaks.
- **Practice** 4 positions: who has more space, what to trade?

### L27 — Open / closed; bishop vs knight (middlegame)
- **Source** `01` Rozman ch. 8 (p. 138–139), ch. 15 (p. 285–290).
- **Euwe** `11` G21 — good bishop vs bad bishop; G15 — the knight beats the bad bishop (p.169–170); G14 — the wrong pawn trade.
- **More** `14` LC p31, p181; `17` WCS ch.5; `18` SC ch.6; `15` WCT ch.7 (open/closed files), Part 2.
- **Idea** open = open lines = bishops; closed = knights, manoeuvre; outposts (protected,
  no enemy pawn can attack) favour knights; the bishop pair grows as the board clears.
- **Practice** 5 positions: which piece is better? what to trade?

### L28 — Pawn structure
- **Source** `01` Rozman ch. 15 (p. 269–284).
- **Euwe** `11` G9 — the unsupported pawn; G14 — 4...c5?; G21 — the base of the chain; G23 — 6...f6 rated "mechanical" (35 % equality).
- **More** `14` LC p31, p62, p127; `17` WCS ch.6; `18` SC ch.3, ch.5; `15` WCT ch.8, ch.3 (4...a6/b5), test 33.
- **Idea** islands/clusters, majorities (a queenside majority is an endgame plan), isolated
  (good with pieces, bad blockaded), backward (no defender), doubled (not automatically
  weak), chains (c3-d4-e5), blockades, pawn breaks (…c5, …f6 vs the Caro Advance).
- **Practice** 4 positions: name the structure + the plan in two sentences.

### L29 — Good rooks & outposts
- **Source** `01` Rozman ch. 15 (p. 292–303).
- **Euwe** `11` G13 — 15.Rxh8+!; G25 — rook activity and side checks; G1 — grabbing with 7.Bxh8?? lets the mate in (p.16–19).
- **More** `14` LC p101, p119, p137, p153; `17` WCS ch.4–5; `18` SC ch.2, ch.4; `15` WCT ch.7 (pigs on the 7th, 1.Re7!), test 64.
- **Idea** rooks come after development; open file (doubling, 7th rank "buzz saw"), rook
  lift, push a pawn to open a file; relative value: a rook that sees nothing isn't a 5-point rook.
- **Practice** 4 positions: which rook is good, which piece is outpost-able.

### L30 — The trade table
- **Source** `01` Rozman ch. 15 (p. 311–313).
- **Euwe** `11` G19 — "pieces count only when they are active" (p.222); G25 — simplifying into a lost ending (p.291); G10 — force off his good piece.
- **More** `14` LC p31, p94, p203; `17` WCS ch.6; `18` SC ch.3; `15` WCT ch.2, ch.13 exceptions, test 39.
- **Idea** trade when ahead in material (simplify — but not below the bare mating force),
  when it gains structure/a weakness/king exposure, or to remove attackers; don't trade when
  behind (fewer pieces = fewer chances) or when it ends your own attack; keep the tension.
- **Practice** 5 "trade or not?" positions — one sentence each.

### L31 — Initiative & threats
- **Source** `02` Capablanca ch. 4 (p. 25–26).
- **Euwe** `11` §24–25 — the sum of all pressure, and whether it can be neutralized; G12 — 12.Nd5!; G23 — accumulation of force on one point.
- **More** `14` LC p35, p38, p139; `17` WCS ch.3; `18` SC ch.1; `15` WCT ch.5, ch.11, Part 2 (Tal, Kasparov).
- **Idea** the initiative is an advantage; keep it, give it only for material; a held threat
  ties down the defence; attack the king only en masse, never break off; "prove it on one
  wing, then shift to the other".
- **Practice** 3 positions: whose initiative, what is threatened?

### L32 — Planning: two weaknesses, both wings
- **Source** `02` Capablanca ch. 5–6.
- **Euwe** `11` G14 — a series of strategic plans + step-check (p.154); G16 — formulate the mating plan first (p.172); G23 — accumulation of force.
- **More** `14` LC p9, p100, p252; `17` WCS ch.6–8; `18` SC ch.5–7; `15` WCT ch.7, test 63 (1.b4!), ch.5.
- **Idea** harass so the opponent must defend the same weak spot with heavy pieces, then create a
  second weakness; "keep freedom of manoeuvre while hampering your opponent".
- **Practice** 3 positions: propose a plan, play 4 moves against the computer's best defence.

## Phase 5 — Putting it together

### L33 — Conversion (playing when ahead)
- **Source** `02` Capablanca ch. 4–5, `01` Rozman ch. 15 trade table. Use when the profile shows conversion of winning positions as a leak.
- **Euwe** `11` G10 — open lines; G11 — Morphy: open the game even at a pawn's cost; G8 — a development edge converted to a pawn; G19 — active pieces.
- **More** `14` LC #30–32; `16` SEC p.184–187; `17` WCS ch.2; `18` SC ch.4; `15` WCT ch.2 (simplify), test 39, ch.13.
- **Idea** when +3: simplify (trade pieces, not pawns), stop counterplay, king safe, no new
  plans; check his only counterplay each move.
- **Practice** 3 winning positions played out vs the computer — win all.

### L34 — Defence
- **Source** `01` Rozman ch. 7 (four defences), `02` Capablanca ch. 4 (initiative vs waiting).
- **Euwe** `11` G1 — 7.Bd4!; G6 — 10.c4!; G17 — 16.Rc4!; G7 — 28.Rf3!; G12 — a bishop to e3 neutralizes the whole diagonal.
- **More** `14` LC #29, p97, p170; `17` WCS ch.3; `18` SC ch.6; `15` WCT ch.5, ch.13, ch.3 (pin defence).
- **Idea** "what does his last move threaten?" before every move; take the initiative when
  attacked; a "safe" pawn-up position with a passive attitude loses.
- **Practice** 4 positions: find the defensive resource (move/capture/protect/block/counter).
- **Lichess practice** Counter Check — https://lichess.org/practice/advanced-tactics/practicestnamcountercheck/CgjKPvxQ

### L35 — The move-by-move checklist
- **Source** `01` Rozman ch. 15 (p. 319–325).
- **Euwe** `11` §2–4 — treat the game as a whole, not move to move; §8 — always play the best move; §19–20 — tactics first; G15 — the tempo exchange rate.
- **More** `14` LC p12–13; `17` WCS p.207; `18` SC ch.4 checklist; `15` WCT ch.1–2 decision table, 'never check just because you can'.
- **Idea** 1. What does my opponent want? 2. CCA for me. 3. Evaluate the candidates.
  4. If nothing forces: improve — better square, more space, pressure a loose piece.
- **Practice** a full 15+10 game with the checklist written out for the first 15 moves.

### L36 — EXAM
- **Source** five positions from the student's own games (one per Phase-1 motif: a fork, a pin/skewer, a back-rank or deflection, a removal-of-defender, a quiet best move).
- **Euwe** `11` Euwe's three error classes (aimless / material over development / tension–diagonal–king) — classify each of the five misses.
- **More** `14` LC #2, #12, #24, #32; `16` SEC tests p.25, 49, 81, 142; `17` WCS tests p.232–240; `15` WCT Part 3 tests 93–137 (sit 93–107 first).
- **Pass** ≥ 4/5 correct; review the misses with the lesson they belong to.

## Map the profile findings to lessons

After the pipeline (`94`) fills `93-player-profile.md`, map each finding to the lesson that
targets it — one line per finding, with the player's own numbers:

- errors concentrated in the middlegame or a move band → L01 (CCA), L02 (fork), L09 (defences), L35 (checklist)
- blunder rate spikes right after an opponent blunder → L01, L03–L09 themes, L34
- conversion below target from winning positions → L33, L30 (trade table)
- a time-control gap (cleaner play at the slower control) → play practice games at that control (L21, L22, L23, L35)
- weakest defences faced → L24
- the opening lines actually played → the matching opening lessons

Record the mapping in `97-progress.md`; do not hard-code the numbers here.

## Lichess practice — official interactive lessons (lichess.org/practice)

Lichess's own 32 interactive lessons (checkmates, fundamental tactics, advanced tactics, pawn
endgames, rook endgames) map one-to-one onto this curriculum — the **Lichess practice**
lines in the cards above carry the deep links. They are official and safe: no vetting
needed, just match them to the level (reduce/skip for stronger players). Use them as
homework or as the practice phase of the lesson.

## Rules of engagement for a lesson chat

- Start by reading `97-progress.md`: find the first lesson not marked done, and the phase's
  reading in `98-study-plan.md` §6 (plus the next Euwe game).
- Open with two positions from `scripts/deck.py due` (3–5 min; record `deck.py result`), then
  teach THAT lesson only. Do not drag in other themes.
- Every lesson cites its `**Source**` (Rozman/Capablanca) and `**Euwe**` line; the worked
  examples include one from Euwe (guess the move before revealing it).
- Engine-check every line before showing it (Stockfish depth 14–20).
- End with the teach-back question, then fill the lesson record in `97-progress.md` (warm-up
  and practice scores, missed deck ids, teach-back words, Euwe class, verdict); the deck sets
  the review dates (1 / 3 / 7 / 21 days); mark the Euwe game if it was done.
- If the student asks a side question, answer it, then return to the lesson.
