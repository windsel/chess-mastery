# 96 — Curriculum template (Rozman + Capablanca)

**This is a template, not a fixed course.** The 36-lesson ladder below is written for a
roughly 800–1300 player. After profiling, reshape it for the player: skip what is already
solid, reorder so the biggest leak comes first, add or replace lessons for their level
(a 1600+ player needs harder books and positions; a 900 player spends longer in phases 1-2).
Save the player's final sequence in `97-progress.md`.

One chat = one lesson. Read `93-player-profile.md` (the player's numbers, if built),
`90-teaching-playbook.md` (how to teach), this file (the lesson), the book reference it
cites, and `97-progress.md` (where the student is). Then design that single lesson.

## The lesson format

1. **Concept first** — 3–5 min of reading: ONE idea, in plain words, from the book (quote the
   source: "Rozman ch. 7: …"). No theory dump.
2. **2–3 worked examples** — from the book or the student's own games, move by move.
3. **Practice — 6 to 8 positions, ALL THE SAME THEME**, graded easiest → harder, ideally **2–4
   moves deep** (find it → see the reply → finish it). Not one-move quizzes. Not mixed themes.
   Sources: the card's **Lichess practice** link (official lesson), the student's own games,
   `/api/puzzle/next?angle=<theme>`, or a vetted public study — see `SKILL.md` →
   "How a lesson is built" and `95` §9.
4. **Debrief** — what the student missed, one-sentence takeaway, log it in `97-progress.md`.

Rejected format: a quiz of five unrelated "find the best move" positions from the
student's blunders with no idea taught (= exam, not lesson), and single-move puzzles. An
exam comes at the end.

## Course map (36 lessons, 5 phases)

| # | Lesson | Source |
|---|---|---|
| **Phase 1 — Tactics & patterns** | | |
| 1 | CCA: checks, captures, attacks — the scan before every move | Rozman ch. 14, ch. 7 |
| 2 | The fork (incl. family fork; fork with check) | Rozman ch. 7, 14 |
| 3 | The pin (absolute / relative; piling up) | Rozman ch. 7 |
| 4 | The skewer | Rozman ch. 7 |
| 5 | Discovered attack & discovered check | Rozman ch. 7, 14 |
| 6 | Removing the defender | Rozman ch. 14 |
| 7 | Deflection & attraction (sacrifices) | Rozman ch. 14 |
| 8 | Zwischenzug (the in-between move) | Rozman ch. 14 |
| 9 | The four defences — how to meet a threat | Rozman ch. 7 |
| 10 | Mating patterns: back-rank, smothered, batteries, mate in 2–3 | Rozman ch. 5 |
| **Phase 2 — Endgame foundations** | | |
| 11 | The three must-know mates: ladder, K+Q, K+R | Rozman ch. 4 |
| 12 | Draws: stalemate, repetition, insufficient material, 50-move | Rozman ch. 6 |
| 13 | K+P: the square rule | Rozman ch. 13 |
| 14 | K+P: opposition | Rozman ch. 13, Capablanca ch. 2 |
| 15 | The free pawn; one pawn holds two | Capablanca ch. 2 |
| 16 | Passed pawns, counting & races | Capablanca ch. 2, Rozman ch. 13 |
| 17 | Rook endings: rook behind the passer, cutting off, Philidor | Rozman ch. 13, Capablanca ch. 2 & 5 |
| 18 | Bishop vs knight; same- and opposite-coloured bishops | Rozman ch. 13, Capablanca ch. 2 |
| **Phase 3 — Opening principles** | | |
| 19 | The three principles: centre → develop → castle → connect rooks | Rozman ch. 2, Capablanca ch. 1 |
| 20 | Opening don'ts & traps (piece twice, early queen, Scholar's/Fool's, pawn-grabbing) | Rozman ch. 1–2, 12; Capablanca ch. 1 |
| 21 | Black: same ideas one tempo down; the three opening families | Rozman ch. 3 |
| 22 | The Italian Game — plans (White) | Rozman ch. 10, Capablanca ch. 6 §32 |
| 23 | The Caro-Kann — plans (Black) | Rozman ch. 11 |
| 24 | Building the repertoire: one answer to every first move | Rozman ch. 9–11 |
| **Phase 4 — Middlegame strategy** | | |
| 25 | Weakness: what is undefended, holes, outposts | Rozman ch. 8, Capablanca ch. 6 |
| 26 | Space & mobility | Rozman ch. 8 |
| 27 | Open / closed positions; bishop vs knight in the middlegame | Rozman ch. 8, 15 |
| 28 | Pawn structure: islands, isolated, doubled, backward, chains | Rozman ch. 15 |
| 29 | Good rooks: open file, 7th rank, rook lift; outposts | Rozman ch. 15 |
| 30 | The trade table — when to trade and when not | Rozman ch. 15 |
| 31 | Initiative & threats | Capablanca ch. 4 |
| 32 | Planning: two weaknesses, playing on both wings | Capablanca ch. 5–6 |
| **Phase 5 — Putting it together** | | |
| 33 | Conversion: playing when you are ahead | Capablanca ch. 4–5, Rozman ch. 15 |
| 34 | Defence: meeting threats, the initiative | Rozman ch. 7, Capablanca ch. 4 |
| 35 | The move-by-move checklist | Rozman ch. 15 (p. 319–325) |
| 36 | EXAM — five positions from the student's own games | profile + games |

---

## Phase 1 — Tactics & patterns

### L01 — CCA: checks, captures, attacks
- **Source** Rozman ch. 14 (p. 252–265), ch. 7 (p. 113–128).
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
- **Source** Rozman ch. 7 (p. 120–123), ch. 14.
- **Idea** One piece attacks two targets → the opponent saves only one. Strongest as a check or a
  knight fork; "family fork" = king + queen + rook.
- **Teach** before playing it: where can the attacked piece go; is the second target defended?
- **Examples** a knight fork with check (e.g. 9.Nd6+ — knight hits king e8 and bishop f5),
  a fork on king + queen (15.Nf6+ → Nxd7), and a failed fork (a knight check that the king
  simply attacks and wins).
- **Practice** 6–8 fork puzzles graded (Lichess theme `fork`), 2–4 moves deep.
- **Lichess practice** The Fork — https://lichess.org/practice/fundamental-tactics/practicestnamthefork/Qj281y1p

### L03 — The pin
- **Source** Rozman ch. 7 (p. 124).
- **Idea** An absolute pin (to king) cannot legally move; a relative pin (to Q/R) can, but
  loses material. Pile up on the pinned piece with a pawn/knight/etc.
- **Teach** a pinned piece is not defending; blocking can pin yourself; how to escape a pin.
- **Practice** 6 positions: find the pin, then pile up; and 2 where the pin is fake.
- **Mastered when** the student names the pinned piece and the piece that pins it before moving.
- **Lichess practice** The Pin — https://lichess.org/practice/fundamental-tactics/practicestnamthepin/9ogFv8Ac

### L04 — The skewer
- **Source** Rozman ch. 7.
- **Idea** Attack the bigger piece in front; when it moves, take the one behind — usually a
  check with queen or rook on a line.
- **Practice** 6 skewer puzzles; contrast with the pin ("pin attacks the front piece, skewer
  attacks the back").
- **Mastered when** the student tells pin from skewer correctly in 5 random positions.
- **Lichess practice** The Skewer — https://lichess.org/practice/fundamental-tactics/practicestnamtheskewer/tuoBxVE5

### L05 — Discovered attack & discovered check
- **Source** Rozman ch. 7, ch. 14 (p. 261 — 1.d5+ Milner-Barry).
- **Idea** mover and the piece behind it each make a threat; a discovered check is the most
  forcing (every reply is a king move).
- **Practice** 6 positions: the move is not the one that captures — it is the one that moves
  out of the way.
- **Mastered when** the student spots a discovered check where the moved piece also attacks.
- **Lichess practice** Discovered Attacks — https://lichess.org/practice/fundamental-tactics/practicestnamdiscoveredattacks/MnsJEWnI · Double Check — https://lichess.org/practice/fundamental-tactics/practicestnamdoublecheck/RUQASaZm

### L06 — Removing the defender
- **Source** Rozman ch. 14 (p. 258–259), ch. 5 (p. 92–93 Rxf5 sac).
- **Idea** the mating/winning square has one guard — attack the guard, deflect it, take it.
- **Practice** 6 positions; include one from the student's games if found.
- **Mastered when** after a failed mate the student asks "who defends the square?".
- **Lichess practice** Undermining — https://lichess.org/practice/advanced-tactics/practicestnamundermining/udx042D6 · Overloaded Pieces — https://lichess.org/practice/fundamental-tactics/practicestnamoverloadedpieces/o734CNqp

### L07 — Deflection & attraction
- **Source** Rozman ch. 14 (p. 262–264).
- **Idea** give material to drag a defender off the line (deflection) or onto a square
  (attraction) — sacrifice builds the mate.
- **Practice** 5–6 sacrifice puzzles; always "what is the queen's square after it goes?".
- **Mastered when** the student sees that a sac works because the defender is overloaded.
- **Lichess practice** Deflection — https://lichess.org/practice/advanced-tactics/practicestnamdeflection/kdKpaYLW · Attraction — https://lichess.org/practice/advanced-tactics/practicestnamattraction/jOZejFWk

### L08 — Zwischenzug
- **Source** Rozman ch. 14 (p. 259–260).
- **Idea** a forcing in-between move before the expected recapture (check or big threat).
- **Practice** 5 positions where the obvious recapture is wrong.
- **Mastered when** the student asks "is there a check/capture first?" before recapturing.
- **Lichess practice** Zwischenzug — https://lichess.org/practice/fundamental-tactics/practicestnamzwischenzug/ITWY4GN2

### L09 — The four defences
- **Source** Rozman ch. 7 (p. 119).
- **Idea** when a piece is attacked: 1 move it (with a threat) → 2 capture the attacker → 3
  protect it → 4 block (best when the blocker attacks).
- **Teach** a defended piece attacked by a cheaper piece is in trouble; "attacking" an equal
  piece that attacks back is only a trade.
- **Practice** 6 positions: is the piece really lost? find the only defence.
- **Mastered when** the student stops grabbing and checks the four defences in order.
- **Lichess practice** Desperado — https://lichess.org/practice/advanced-tactics/practicestnamdesperado/0YcGiH4Y (advanced; optional)

### L10 — Mating patterns
- **Source** Rozman ch. 5 (p. 83–98).
- **Idea** solo acts (back-rank, queen diagonal, smothered) and two-piece mates (batteries: Q+B,
  Q+R; Q+N converges from two angles). Make **luft** (h3/h6) to avoid back-rank.
- **Teach** method for mate in 2–3: "if I had two or three moves in a row, where would the
  queen go?" then pick the most forcing route.
- **Practice** 6–8 mate-in-2/3 puzzles (theme `mateIn2`), plus 2 back-rank defences.
- **Mastered when** the student spots back-rank mate and makes luft before it happens.
- **Lichess practice** Checkmate Patterns I — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsi/fE4k21MW · II — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsii/8yadFPpU · III — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsiii/PDkQDt6u · IV — https://lichess.org/practice/checkmates/practicestnamcheckmatepatternsiv/96Lij7wH · Piece Checkmates II — https://lichess.org/practice/checkmates/practicestnampiececheckmatesii/Rg2cMBZ6

## Phase 2 — Endgame foundations

### L11 — The three must-know mates
- **Source** Rozman ch. 4 (p. 68–81).
- **Idea** ladder (two heavy pieces, alternate checking/cutting), K+Q (knight opposition,
  copycat, never check until the last), K+R (own king takes opposition; rook cuts a file).
- **Practice** play them out vs the computer: 3 games each from random start (Lichess practice:
  lichess.org/practice → checkmates).
- **Mastered when** the student mates the computer in all three without a hint.
- **Lichess practice** Piece Checkmates I — https://lichess.org/practice/checkmates/practicestnampiececheckmatesi/BJy6fEDf · Knight & Bishop Mate — https://lichess.org/practice/checkmates/practicestnamknightandbishopmate/ByhlXnmM

### L12 — Draws
- **Source** Rozman ch. 6 (p. 100–112).
- **Idea** stalemate is the main self-inflicted draw: count the enemy king's moves before any
  capture; check for perpetual before grabbing.
- **Practice** 4 positions: draw by stalemate/perpetual, 2: win avoiding stalemate.
- **Mastered when** the student never stalemates in the drills.
- **Lichess practice** Underpromotion — https://lichess.org/practice/advanced-tactics/practicestnamunderpromotion/49fDW0wP (advanced; optional)

### L13 — K+P: the square rule
- **Source** Rozman ch. 13 (p. 236–237).
- **Idea** draw the square from pawn to promotion: the defending king inside it and to move
  catches the pawn.
- **Practice** 6 races, both colours.
- **Mastered when** the student says the count before running.
- **Lichess practice** Key Squares — https://lichess.org/practice/pawn-endgames/practicestnamkeysquares/xebrDvFe

### L14 — K+P: opposition
- **Source** Rozman ch. 13; Capablanca ch. 2 (p. 14–16).
- **Idea** kings on the same line, even count of squares between → the player to move owns
  the opposition; king in front of the pawn with one square between; rook-pawn corner draw.
- **Practice** 6 K+P positions win/draw.
- **Mastered when** the student wins K+P vs K with the king in front.
- **Lichess practice** Opposition — https://lichess.org/practice/pawn-endgames/practicestnamopposition/A4ujYOer

### L15 — The free pawn; one pawn holds two
- **Source** Capablanca ch. 2 (p. 12–13).
- **Idea** advance the pawn with no enemy pawn in front; don't let one enemy pawn hold two
  (1.a4? a5! draws); the centre pawn makes the passed pawn when 3+ pawns are opposed.
- **Practice** 6 small pawn positions.

### L16 — Passed pawns, counting & races
- **Source** Capablanca ch. 2 (p. 13–14), Rozman ch. 13 (p. 236–241).
- **Idea** count king-arrival first, then pawn-arrival; the first queen takes the second;
  the outside passer drags the king; two weaknesses cannot both be covered.
- **Practice** 5–6 counting positions.
- **Lichess practice** 7th-Rank Rook Pawn (pawn endgames) — https://lichess.org/practice/pawn-endgames/practicestnam7thrankrookpawn/pt20yRkT

### L17 — Rook endings
- **Source** Rozman ch. 13 (p. 245–247), Capablanca ch. 2, 5.
- **Idea** cut the king off; rook behind the passer; the forcing rook check before the pawn
  push; Philidor (rook to the 6th, back-rank checks).
- **Practice** 4 R+P v R positions (win + draw side).
- **Mastered when** the student puts the rook behind the passed pawn unprompted.
- **Lichess practice** 7th-Rank Rook Pawn & Passive Rook vs Rook — https://lichess.org/practice/rook-endgames/practicestnam7thrankrookpawn/MkDViieT · Basic Rook Endgames — https://lichess.org/practice/rook-endgames/practicestnambasicrookendgames/pqUSUw8Y · Intermediate Rook Endings — https://lichess.org/practice/rook-endgames/practicestnamintermediaterookendings/heQDnvq7 · Practical Rook Endings — https://lichess.org/practice/rook-endgames/practicestnampracticalrookendings/wS23j5Tm

### L18 — Bishop vs knight; bishop endings
- **Source** Rozman ch. 13, Capablanca ch. 2 (p. 16–19).
- **Idea** opposite-coloured bishops = draw even a pawn down (sac the bishop for the last
  pawn); same-coloured bishops: own pawns on the opposite colour, freeze his, wake the king;
  bishop better with pawns on both wings; knight in a locked block.
- **Practice** 5 endings: which minor to keep?
- **Lichess practice** Knight & Bishop Mate — https://lichess.org/practice/checkmates/practicestnamknightandbishopmate/ByhlXnmM

## Phase 3 — Opening principles

### L19 — The three principles
- **Source** Rozman ch. 2; Capablanca ch. 1 (p. 9–10).
- **Idea** Centre → Develop → Castle → connect rooks; golden moves list (e4/d4, Nc3/Nf3,
  Bc4/Bf4, O-O, Qd2, Rad1, Rfe1); king's safety first.
- **Practice** 4 openings — the student plays the first 8 moves with the principle explained; then
  review each move against the principle.
- **Mastered when** after 8 moves the student has castled, both knights out, both bishops out, no piece
  moved twice.

### L20 — Opening don'ts & traps
- **Source** Rozman ch. 1–2 (Scholar's/Fool's mate), ch. 12 (Englund / blackburne), Capablanca ch. 1.
- **Idea** don't move a piece twice before move 8; don't bring the queen out early; no rook
  pawn moves instead of development; don't grab every offered pawn — run CCA first.
- **Practice** 4 positions: spy the trap before it bites (and see the Scholar's mate refutation).

### L21 — Black's side
- **Source** Rozman ch. 3.
- **Idea** same three principles one tempo down; three families — traditional (…e5/…d5),
  set-up (…g6/…Bg7/…d6), building-block (…c6+d5, …e6+d5).
- **Practice** 3 short Black openings to the 8-move point.
- **Mastered when** every black opening reaches a legal castled shape without help.

### L22 — The Italian Game (White opening)
- **Source** Rozman ch. 10 (p. 152–181), Capablanca ch. 6 §32 (the Ruy bind).
- **Idea** 1.e4 e5 2.Nf3 Nc6 3.Bc4 — 3...Bc5 the Giuoco Piano: c3, d4, Nbd2, O-O and the
  plan on f4/f5 or d4-d5; the 4.b4 Evans gambit; the king-side space trade-off.
- **Practice** play 2 short games: Italian main line, one with the Evans.
- **Mastered when** the student explains the plan of both lines in a sentence each.

### L23 — The Caro-Kann (Black opening)
- **Source** Rozman ch. 11 (p. 182–191).
- **Idea** 1.e4 c6 2.d4 d5 — vs 3.e5 (Advance) play ...c5, ...Nc6 or the ...Bf5 plan; vs
  3.Nc3 dxe4; vs the Exchange, normal development. The common line is the Advance
  Botvinnik-Carls (c3/Nc6/Nf3/Bg4).
- **Practice** the three White answers after 1.e4 c6 — 8 moves each.
- **Mastered when** the student says the plan against e5, Nc3, exd5.

### L24 — Building the repertoire
- **Source** Rozman ch. 9–11.
- **Idea** one first move repeated (e4); one system per opponent's first move — Italian/Evans
  as White, Caro-Kann vs e4, a plan vs d4/Nf3/c4 as Black.
- **Practice** a one-page repertoire card from the student's own games; then test: 3 openings without help.

## Phase 4 — Middlegame strategy

### L25 — Weakness
- **Source** Rozman ch. 8 (p. 130–134), Capablanca ch. 6 (holes).
- **Idea** a weakness = piece/square defended 0–1 times; pawns guard only their own colour —
  the hole (f6-type); the square test: defenders, enemy pawns on the opposite colour.
- **Practice** 5 positions: find the weak square, put a piece there.

### L26 — Space & mobility
- **Source** Rozman ch. 8 (p. 136–138).
- **Idea** space = squares you control in his half; more space = more mobility; trade the
  pieces that hold it, not the pawns; if you lack space trade pieces and push pawn breaks.
- **Practice** 4 positions: who has more space, what to trade?

### L27 — Open / closed; bishop vs knight (middlegame)
- **Source** Rozman ch. 8 (p. 138–139), ch. 15 (p. 285–290).
- **Idea** open = open lines = bishops; closed = knights, manoeuvre; outposts (protected,
  no enemy pawn can attack) favour knights; the bishop pair grows as the board clears.
- **Practice** 5 positions: which piece is better? what to trade?

### L28 — Pawn structure
- **Source** Rozman ch. 15 (p. 269–284).
- **Idea** islands/clusters, majorities (a queenside majority is an endgame plan), isolated
  (good with pieces, bad blockaded), backward (no defender), doubled (not automatically
  weak), chains (c3-d4-e5), blockades, pawn breaks (…c5, …f6 vs the Caro Advance).
- **Practice** 4 positions: name the structure + the plan in two sentences.

### L29 — Good rooks & outposts
- **Source** Rozman ch. 15 (p. 292–303).
- **Idea** rooks come after development; open file (doubling, 7th rank "buzz saw"), rook
  lift, push a pawn to open a file; relative value: a rook that sees nothing isn't a 5-point rook.
- **Practice** 4 positions: which rook is good, which piece is outpost-able.

### L30 — The trade table
- **Source** Rozman ch. 15 (p. 311–313).
- **Idea** trade when ahead in material (simplify — but not below the bare mating force),
  when it gains structure/a weakness/king exposure, or to remove attackers; don't trade when
  behind (fewer pieces = fewer chances) or when it ends your own attack; keep the tension.
- **Practice** 5 "trade or not?" positions — one sentence each.

### L31 — Initiative & threats
- **Source** Capablanca ch. 4 (p. 25–26).
- **Idea** the initiative is an advantage; keep it, give it only for material; a held threat
  ties down the defence; attack the king only en masse, never break off; "prove it on one
  wing, then shift to the other".
- **Practice** 3 positions: whose initiative, what is threatened?

### L32 — Planning: two weaknesses, both wings
- **Source** Capablanca ch. 5–6.
- **Idea** harass so the opponent must defend the same weak spot with heavy pieces, then create a
  second weakness; "keep freedom of manoeuvre while hampering your opponent".
- **Practice** 3 positions: propose a plan, play 4 moves against the computer's best defence.

## Phase 5 — Putting it together

### L33 — Conversion (playing when ahead)
- **Source** Capablanca ch. 4–5, Rozman ch. 15 trade table. Use when the profile shows
  conversion of winning positions as a leak.
- **Idea** when +3: simplify (trade pieces, not pawns), stop counterplay, king safe, no new
  plans; check his only counterplay each move.
- **Practice** 3 winning positions played out vs the computer — win all.

### L34 — Defence
- **Source** Rozman ch. 7 (four defences), Capablanca ch. 4 (initiative vs waiting).
- **Idea** "what does his last move threaten?" before every move; take the initiative when
  attacked; a "safe" pawn-up position with a passive attitude loses.
- **Practice** 4 positions: find the defensive resource (move/capture/protect/block/counter).
- **Lichess practice** Counter Check — https://lichess.org/practice/advanced-tactics/practicestnamcountercheck/CgjKPvxQ

### L35 — The move-by-move checklist
- **Source** Rozman ch. 15 (p. 319–325).
- **Idea** 1. What does my opponent want? 2. CCA for me. 3. Evaluate the candidates.
  4. If nothing forces: improve — better square, more space, pressure a loose piece.
- **Practice** a full 15+10 game with the checklist written out for the first 15 moves.

### L36 — EXAM
- **Source** five positions from the student's own games (one per Phase-1 motif: a fork, a
  pin/skewer, a back-rank or deflection, a removal-of-defender, a quiet best move).
- **Pass** ≥ 4/5 correct; review the misses with the lesson they belong to.

## Map of profile findings to lessons

- errors peak moves 10–29, blunder rate 9.2 % → L01 (CCA), L02 (fork), L09 (defences), L35 (checklist)
- switches off after opponent's blunder (31 % vs 9 %) → L01, L03–L09 themes, L34
- conversion 63 % of +3 → L33, L30 (trade table)
- 15+10 cleaner than 10+0 (2.40 vs 3.40 blunders/game) → play practice games at 15+10 (L22, L23, L35)
- weakest defences faced 1.e4 e6 / 1.d4 Nf6 / 1.d4 e6 → L24
- main opening lines: Italian, Evans, Caro-Kann Advance Botvinnik-Carls (38 games) → L22, L23

## Lichess practice — official interactive lessons (lichess.org/practice)

Lichess's own 32 interactive lessons (checkmates, fundamental tactics, advanced tactics, pawn
endgames, rook endgames) map one-to-one onto this curriculum — the **Lichess practice**
lines in the cards above carry the deep links. They are official and safe: no vetting
needed, just match them to the level (reduce/skip for stronger players). Use them as
homework or as the practice phase of the lesson.

## Rules of engagement for a lesson chat

- Start by reading `97-progress.md`: find the first lesson not marked done.
- Teach THAT lesson only. Do not drag in other themes.
- Engine-check every line before showing it (Stockfish depth 14–20).
- If the student asks a side question, answer it, then return to the lesson.
- End by appending a row to `97-progress.md` (date + verdict + 1 line on what went wrong).
