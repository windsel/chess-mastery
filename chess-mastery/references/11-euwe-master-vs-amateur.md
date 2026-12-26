# 11 — Euwe & Meiden, *Chess Master vs Chess Amateur* (1963)

> **Standalone:** everything needed to teach this material is stated in this file. Page numbers are provenance from the printed book, not a lookup you have to make.

25 games, master against amateurs of rising strength (beginner → coffeehouse → book player). Each game is chosen for **one** typical amateur error and the master's standard punishment, so the book reads as a catalogue of amateur failure modes, not a games collection. The original is descriptive; moves below are modern algebraic. Page refs are book pages (printed in the OCR text). Scores cross-checked against the algebraic transcription in lichess study `es6lMC7X`; diagrams are lost in the OCR.

**Game scores in the skill:** `references/games/euwe-master-vs-amateur.pgn` — all 25 games, `Euwe G1` … `Euwe G25`, legal-move checked. Play a game from the PGN for the guess-the-move drill (`96` → the Euwe strand); this file gives the error, the punishment and the quotation for each move.

## The thesis (Preface p. v; §1–13, p. ix–xv)

- Master's errors are "almost imperceptible"; the amateur makes many. **"Errors are a progressive evil: three errors in the same game are much more serious than three times one error"** (§7, p. xii). Each weak move buys the master another increment.
- The master "treats the game as a whole, each move being part of a certain strategical or tactical concept"; the amateur "plays from move to move", often "simply in order to be moving" (§2–4, p. ix–x).
- **Always play the best move, whatever the opponent** (§8, p. xii): never a gamble on his blunder, "even against the weakest amateur". Two reasons given — a refutation embarrasses you, and analysts will read the score.
- Rules are defaults: when the position demands it, break them *and justify it by analysis* (§16, p. xviii–xix). Games 2, 10, 12, 19, 20 are rule-breaking with proof.
- Quiet position → strategy; the moment pieces touch → tactics, and "tactics must take precedence" (§19–20, p. xix–xx). The amateur does the opposite: no plan when quiet, no calculation when sharp.
- Everything turns on **pressure and its neutralization** (§24–25, p. xxii): the master sums all pressure, the amateur sees only the last threat. Failing to neutralize = initiative surrendered by move 8.
- Advantages form a scale, small → big: tempo, good bishop, open file → advanced passed pawn, weakened king, material. Accumulate small ones; convert temporary into permanent (§34–35, p. xxvi–xxvii).
- Attack is justified only by a *characteristic* — mass on the wing, weakened king, many pieces ready. Otherwise "one should try to attain them rather than attack immediately" (§30, p. xxv).

## How to use the book (p. xxix–xxxi)

- First pass: the moves and the reasons for them. Second pass: the variations (a pocket set for those, per the author).
- Work actively: cover the master's move, guess it, then compare ("How to Use the Book", p. xxxi).
- The book deliberately analyses variations "favorites of amateur players... never seen in tournament play" — the *how to refute your clubmates* material (p. xxix–xxx).
- No closing summary: the introduction is the theory, the 25 games are the evidence.

## Three amateur types (§10, p. xiii)

- **Beginner** — "almost total lack of purpose", lost pieces, initiative surrendered early. Games 1–8.
- **Coffeehouse player** — non-book, plausible, tactically sharp from experience; hands over small weaknesses the master accumulates. Games 9–14, 17–20.
- **Book player** — accurate opening, then no strategy, "simply playing the game from move to move"; errors start in the middlegame. Games 15–16, 21–25.
- **~1100 level = book player's opening + beginner's tactical lapses.** Core reading: G3–G6, G8–G12, G16, G19, G23, plus the tempo rules in G9/G15.
- **How the course uses this book**: every lesson card in `96-curriculum.md` has an `**Euwe**`
  line (game G# or section); the core 12 games are a one-a-week strand (`98` §6, tracker in
  `97`); the error classes tag every blunder in review (`98` §4).

## Diagnostic catalogue — what the amateur did (game, page)

- Aimless move "simply in order to be moving"; a pawn push unrelated to the centre (2.a4, 3...h6). G1 p.2; G10 p.102.
- Pawn chains copied for their look (3.b3 + 4.g3) — structure without its idea. G1 p.2–3.
- **Incomplete fianchetto → holes** at h3/f3 with no bishop on g2 (4.g3). G3 p.17.
- Fianchetto at random, no centre play (3...b6, 3...g6, both bishops). G13 p.133; G14 p.144.
- Queen out early, then moved again and again: 2.Qh5 4.Qf3 5.Qb3 (G7 p.63–65); 2...Qxd5 (G15 p.157); 6.Qg4–7.Qxg7 raid (G22 p.261).
- Same piece twice in the opening: 4.Na4 (G4 p.29); Nc3–e2–c1–b3 (G8 p.77–80); 3.c5 then supporting it (G9 p.94).
- Slow pawn move that takes the knight's own square: 3.c3 Ponziani — Black's ...d5 only works because of it (G5 p.41–42).
- **Easing the tension for the opponent**: 3.c5 in the QGD "facilitates the opponent's play" (G9 p.93).
- Pushing a pawn you cannot support (3.c5 4.b4 5.Qa4+ 6.Qa3), then spending tempi to defend it. G9 p.92–95.
- Chasing material at the cost of development: 1.e4 e5 2.Nf3 d6 3.d4 exd4 4.Bc4 c5 5.c3 dxc3 6.O-O cxb2. G11 p.113–115.
- Accepting a sacrifice without asking its motive (G2 p.12); taking the "Grecian gift" on h7 (G19 p.222).
- Castling into a prepared attack: 8...O-O?? with Ng5/Bd3/Qh5 aimed at h7. G19 p.220–221.
- Simplifying into a lost ending, king left in the centre (G25 p.291).
- Pawn-hunting while the king is in danger — "Don't go Pawn hunting when your house is on fire!" (19...QxP??). G12 p.129.
- Refusing to look for the way out: 7.Bd4! saves a piece (G1 p.19); 16.Rc4! holds (G17 p.200).
- Playing on in a dead position (G3 p.26: "resign and get on with the next game") — but never resign 1–2 pawns down without counterchances (G6 p.61).

## Punishment rules (Euwe's how)

**Opening / development**
- Meet a premature attack with developing moves that also cover the threat: 2...Nc6, 3...g6, 4...Nf6 (G7). The raider's queen makes three moves, the "attack" dies of old age.
- Behind in development yourself? Open the game: Morphy's method — "get an advantage in development; open up the game, if necessary by sacrificing Pawns or even pieces; then overwhelm" (G11 p.113). In open positions "it is often worth a Pawn or two" (G10 p.104).
- Win tempi by threat, not by hope: an attack that forces a reply is a free move (G10 p.110; G14 p.154).
- Force off the opponent's best defensive piece (23.Ng6+! G10 p.111; 15...Bxf3 G11 p.119) — exchange *his* good piece, keep yours.
- Take the centre with pawns against a flank fianchetto, and keep the tension (G9 p.93; G21 p.242).
- Against a fianchetto without centre play: occupy the centre, then h4–h5; the b/g pawn is the target (G13 p.131–133: 12.h5, 15.Rxh8+).
- No weakness anywhere? "Not even a master can get an advantage... he must wait for a weak move" — then 12.Nd5! splits the camp (G12 p.125–126).

**Attack**
- Only with a target and a superiority; a "granite wall" (G8 p.81) is not a target.
- Enemy king in the centre → open the position (20...d5! G4 p.38; ...c5 in G6; G22 p.266).
- A spearhead pawn on e5 restrains the king's flight squares (G19 p.222).
- Bring pieces with check and threat; use "step-check" to reposition the queen when there is no mate yet (G14 p.154).
- When sacrificing: everything or nothing — and always examine the *decline* line (G19 p.222). "Pieces count only when they are active."
- "Open lines favour the side which has the attack" (G24 p.289; G10 p.110).

**Defence (when the master is the one under attack)**
- Always look for the one saving move: 7.Bd4 (G1 p.19), 10.c4! creating the b2 flight square (G6 p.60), 16.Rc4! (G17 p.200), 28.Rf3! a rook to keep air (G7 p.75). A lost position is not a lost game until mate.
- Neutralize with counterpressure: a bishop to e3 kills the whole diagonal (G12 p.125).

**Endings**
- Knight vs bad bishop: the knight works both wings, the bishop has no square — the doubled isolated pawns built it (G15 p.169–170).
- R+P: flight square, side checks, **lose a tempo deliberately** to hand back the zugzwang; "the King must get in front of his Pawns" (G25 p.303–304).

## The 25 games

| # | Opening | Topic | Amateur's error (algebraic) | p. |
|---|---|---|---|---|
| 1 | Bird 1.f4 | the mating pattern | 4.g3, 5...Bxf4, king on e1: 8...Qxg3# | 1 |
| 2 | Damiano 2...f6 | the discarded line | 2...f6 opens both diagonals; 3.Nxe5! sac cleans up | 9 |
| 3 | Four Knights | characteristics of the beginner | 4.g3 without Bg2 → holes | 16 |
| 4 | 1.e3 | proper play against the beginner | 3.Nc3 4.Na4?? 10.b3??; 26...Bb2# | 28 |
| 5 | Ponziani 3.c3 | opening play | 3.c3 d5! (c3 took the knight's square) | 40 |
| 6 | French 3.e5 | ideas in "book" openings | 3.e5 4.dxc5 7.Bxc6+ bxc6, king walk; 15...Rb8+ 16 resigns | 52 |
| 7 | 2.Qh5 | warranted / unwarranted attack | queen 3 moves; windmill after ...Qxg2 sac | 62 |
| 8 | Four Knights | superiority in development | Nc3–e2–c1–b3; development edge converted to a pawn | 77 |
| 9 | QGD 3.c5? | exploitation of non-book line | 3.c5 4.b4 5.Qa4+ 6.Qa3; pawn can't be held | 92 |
| 10 | 3...h6 (Italian) | loss of tempo | 3...h6; White sacs a pawn for two tempi | 102 |
| 11 | Philidor | advantage in space and time | 6...cxb2, 13...NxP; 21.Nf7# | 113 |
| 12 | Ruy 3...Nge7 | cutting communication | 12.Nd5! divides the army | 121 |
| 13 | double fianchetto | play against the fianchetto | 3...g6 random; 12.h5, 15.Rxh8+! | 131 |
| 14 | K-side fianchetto | series of strategic plans | 4...c5? the wrong way to neutralize the centre; 5.dxc5 | 143 |
| 15 | Center Counter | tempi and half-tempi | 2...Qxd5; doctrines of tempo value | 156 |
| 16 | QGA | formulation of a mating plan | queen to g4/h5, king in centre; mates A/B/C | 172 |
| 17 | Center Counter Gambit | the nature of the gambit | accepts, 4.Bb5, 16.Re2?; 19...exf4 resigns | 191 |
| 18 | Göring Gambit | search for the best tactical moves | 4...dxc3 9...Na5; 23.Be5 resigns | 203 |
| 19 | QGD 2...Nf6 | bishop sacrifice on KR7 | 8...O-O?? into 10.Bxh7+ | 216 |
| 20 | QGD 5...Nb6 | when to ignore "development first" | 9.e5, 13.Ne4, 15.Rxc5! | 229 |
| 21 | French Classical | strong square, Good Bishop | bad bishop locked by own pawns; 30.Nf3 resigns | 240 |
| 22 | French Winawer | play on two fronts | 6.Qg4 7.Qxg7; queen never rejoins; 21...Qb5# | 259 |
| 23 | French A–C 6.h4 | accumulation of force | 6...f6 "mechanical" (Euwe rates it 35% equality) | 268 |
| 24 | KG Allgaier | piece sac to drag the king out | 6.Nxf7! Kxf7; 18.Bd6+ resigns | 280 |
| 25 | Giuoco Piano | play against King in centre | exchanges leave White's king in the middle | 291 |

## Twelve most instructive games

- **G1 (p.1)** 1.f4 d5 2.a4 e6 3.b3 c5 4.g3 Bd6 5.Bb2 **Bxf4!** 6.Bxg7 Qg5 7.Bxh8 Bxg3+ 8.hxg3 Qxg3#. The Fool's-mate pattern (Q on h4/g5 × g3) tracked from move 5; and 7.Bd4! existed.
- **G2 (p.9)** 1.e4 e5 2.Nf3 f6?! 3.Nxe5! fxe5 4.Qh5+ g6 5.Qxe5+ Qe7 6.Qxh8 Qxe4+ 7.Kd1 Qe6 8.Bd3 Be7 9.Qxh7 12.Re1+ 13.Qxf8#. A "discarded line" refuted by a known sacrifice; the rules ("no early queen") are suspended because mate is concrete.
- **G3 (p.16)** 4.g3 leaves h3/f3 holes; 4...Bb4 5.a3 Bxc3 6.dxc3 Nxe4 and every black piece aims at the holes; 21...Nd2+ forks.
- **G7 (p.62)** 1.e4 e5 2.Qh5 Nc6 3.Bc4 g6 4.Qf3 Nf6 5.Qb3 Qe7 6.Nf3 — three queen moves, Black develops; later 23...Qxg2+ Zwickmühle ends 30...Rf2#.
- **G10 (p.102)** 3...h6? 4.d4 exd4 5.c3! — a pawn for two tempi; 22.Rd7, 23.Ng6+! (forcing the exchange of Black's best bishop), 25.Qg4+ resigns.
- **G11 (p.113)** 4.Bc4 c5 5.c3 dxc3 6.O-O cxb2 7.Bxb2 — Black is two pawns up with nothing developed; White's answer is 21.Nf7#. Morphy's method in one game.
- **G13 (p.131)** centre first, then 12.h5; **15.Rxh8+!** Bxh8 16.Bxg6 17.Bxf7+! 26.Qxd8#. The anti-fianchetto recipe.
- **G15 (p.156)** tempo taxonomy: decisive in wild positions, worthwhile in open, worthless in closed, decisive again in the ending; "half-tempi" (Be2/Bd2) and a knight beating a bad bishop.
- **G19 (p.216)** 9.e5 10.Bxh7+! 11.Ng5+ — the five conditions for the sac are listed at p.216–217; "the simple key" is 9.e5 driving the defender off f6.
- **G23 (p.268)** 6.h4 f6 7.Qh5+ Kf8 22.Ng5+ Kxg5 25.h5! — accumulation of force on one point, then a full variation table (p.277–278). The opening's idea, not its moves, is what the amateur missed.
- **G24 (p.280)** 3.Nf3 g5 4.h4 g4 5.Ng5 h6 6.Nxf7! Kxf7 18.Bd6+ — "either wins quickly or doesn't win at all"; open lines are white's.
- **G25 (p.291)** 17...Rxe5+ 18.Kd2 c5 — and a 56-move rook ending won by "losing a tempo", side checks and keeping the king off the pawns (p.303–304).

## What the master sees that the amateur doesn't

1. The **sum of all pressure**, not the last threat (§24) — and whether it can be neutralized at all (§25).
2. **Tempo has an exchange rate** that depends on position type (G15 p.156). "A tempo" is not a fixed unit; half-tempi exist.
3. Weaknesses are **squares**: holes (G3), outposts/strong squares no pawn can attack (G21 p.240), the base of a pawn chain (G21 p.242).
4. The king is a **liability while it is in the centre** and the queens are on — and may even be better there once they come off (G25 p.291, the ironic reversal).
5. The opponent's **type** (§10) tells you what to offer him: a gambit to a materialist, a quiet plan to a tactician.
6. A move can be **wrong by rule and right by analysis** (8.Bd3 before d4, G2 p.14; pawn sacs in G10; 12.Nd5 in G12) — and right by rule, wrong here (2...f6, 3.c5, 3...h6).
7. Every sacrifice has a **price and a return**; check the decline line before accepting or offering.
8. The endgame is **planned before the middlegame ends** (G21's "plan A" at move 27).
9. Win by **picture first**: state the if-position ("I could mate if..."), then find the moves that reach it (G16 p.172).
10. **Material is a proxy for activity**: "pieces count only when they are active" (G19 p.222).

## Drills

- **Tag 20 blunders into three Euwe classes**: (a) aimless, (b) material over development, (c) tension/diagonal/king. Expect (c) to dominate around 1100; weekly target ≤2 class-c blunders per game.
- **Queen-sortie defence, 6 games**: bots open 2.Qh5 or 3.Bc4/4.Qf3; punish by move 10 *without* moving a piece twice (model: G7).
- **Same-piece-twice audit**: in the first 10 moves of each game, flag any second move by the same piece. Target 0, except deliberate (Nd5/Ng5 plans).
- **Tension test before every c5/d5/f5 push**: can I support it, and does it make his play easier? (G9 3.c5). One review per week of his own pushes.
- **Hole & outpost hunt**: each game, name one hole his own pawn moves create, and whether it was occupied (G3, G21).
- **Mate-pattern week, 10 min/day each**: Q on h4/g5 vs f4+g3 (G1); back-rank queen on f7/f8 (G2); Bxh7+ check-list; Q+N on g5+h7 (G19).
- **Memorise the Bxh7+ conditions** (a–e, p.216–217) and run them against 5 puzzle positions.
- **Conversion drill**: when +1.5 in analysis, list the two moves the master used to open lines (G10, G11, G12). In play: 2 pieces up in development → play the move that opens the position.
- **Step-check drill** (G14 p.154): in an attack, improve the queen by checks only for 3 moves before allowing any other move.
- **R+P ending module**: 10 positions with R+2P vs R+P and the defender's king cut off; learn "king in front of the pawns", losing a tempo, zugzwang (G25).
- **Study ritual** (p. xxxi): 10 games from this book with the master's move covered; guess, then compare; second pass only then on variations.
- **Practical decisions**: resign a piece down without counterchances; keep playing 1–2 pawns down (G6 p.61; G3 p.26). Count how often he plays on hopelessly and loses on time instead.

## Caveats

- 1963 theory: Euwe calls 2...Nf6 in the QGD (Games 19–20) a positional error; it is now perfectly playable (verify: engine). G24's 6.Nxf7 and G18's 4.c3 are "not entirely sound" by his own admission (verify: engine).
- OCR: the scan is two-page spreads, so several page pairs repeat or interleave (Games 19–20, 25 region); a few move numbers are off by 10 (e.g. "7...N-K5ch" for 17...). Quote moves from the algebraic score, never the OCR.
- G23's "percentage equality" figures are Euwe's own estimates, not data.
- All "!"/"?" are the book's; nothing here has been Stockfish-checked.
