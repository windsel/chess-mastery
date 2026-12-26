# Levy Rozman — *How to Win at Chess* (Ten Speed Press, 2023)

> **Standalone:** everything needed to teach this material is stated in this file. Page numbers are provenance from the printed book, not a lookup you have to make.

- IM Levy Rozman (GothamChess), peak 2430. A modern beginner→intermediate course, deliberately built from 3-piece mates upward rather than from the 32-piece board.
- Structure: Basics/notation/scoring/practice (p.13–25) · **Part One**, ch. 1–8, written for 0–800 Elo (p.26) · **Part Two**, ch. 9–15, written for 800–1200 (p.142) · Key Terms (p.330–334).
- Page refs are the source-PDF page markers (ebook pagination; the print edition runs shorter — the index puts Ch. 15 at pp. 208–249 vs p.267–329 here).
- His own coinages: **golden moves**, **knight opposition** (a piece placed a knight's move from the enemy king), **solo-act mate**, **danger levels**, **CCA**. Standard wording for knight opposition is "knight-distance" / "a knight's move away".
- Statistical claims (win rates, game counts) are 2022 chess.com/Lichess samples, cited as motivation, not theory — treat as illustrative.

## Ch 1 — How to (Literally) Win (p.27–33)
- Four ways a game is won: checkmate, resignation, flag-fall, abandonment. Mate can be built with as few as 3 pieces on the board — that is the right place to start teaching.
- Resignation is an elite courtesy only; below master level **never resign** — play until mate or flag (p.30). Practical, not a strength claim: at 1100 opponents still err.
- Scholar's Mate (4 moves, Qh5 + Bc4 → Qxf7#) and Fool's Mate (2 moves, ...Qh4#) given as the two fastest disasters: recognise both, aim for neither.
- Flag-fall loses *unless* the opponent cannot mate "by any possible series of moves" (insufficient material, p.31–32).
- Clock only runs on your own move; play unclocked while learning, then learn to budget minutes.

## Ch 2 — Opening with White (p.36–53)
- **Golden moves** = the ten-move dream position if White were allowed to move alone: e4, d4, Nc3, Nf3, Bc4, Bf4, O‑O, Qd2, Rad1, Rfe1 (p.39–41). Shorthand: **Centre → Develop → Castle → connect rooks**.
- Why the centre: knight on a central square has 8 moves (corner: 2), bishop 13; "mobility is increased from the centre" (p.38–39). 20 legal first moves each side → 400 positions after one move each (p.38).
- Do/Don't table (p.38): take the centre, develop, castle / don't push flank pawns or edge pieces, don't move one piece twice unless it wins material, don't bring the queen out early.
- e4 lines named: 1.e4 e5 2.Nf3 Nc6 3.Bc4 **Italian**; 3.Bb5 **Ruy López**; 1.e4 c5 2.Nf3 d6 3.d4 cxd4 4.Nxd4 Nf6 5.Nc3 a6 **Najdorf**; 1.e4 e5 2.Nf3 Nc6 3.d4 **Scotch** (p.42–44, 56–57).
- d4 lines named: **London** (d4 + Bf4 + pawn pyramid), **Queen's Gambit** 1.d4 d5 2.c4, QGA 2...dxc4 3.e4 (centre for a pawn), QGD 2...e6 (p.44–47).
- Rule: pick one first move and repeat it; "don't mess around with both" e4 and d4 (p.45). Book says e4 is 2× as popular as d4 and together ~80% of games (p.45) but later says 90–95% (p.182) — internal inconsistency, (verify: database).
- Scholar's Mate is a Black-side defence lesson, not a White repertoire. Note f7 is the only Black pawn defended by the king alone (p.48).
- Anti-pattern: early queen sortie just loses tempi to ...Nc6/...Nf6 with tempo on the queen.

## Ch 3 — Opening with Black (p.55–66)
- Same three principles, one tempo down; the golden setup exists mirrored for Black.
- Three families: **traditional** (1.e4 e5 2.Nf3 Nc6; vs 1.d4 d5 and 2.c4 e6), **set-up** (KID/Pirc: ...Nf6, ...g6, ...Bg7, ...d6, O‑O against anything; Dutch ...f5 against anything but e4), **building-block** (central pawn pre-supported: Caro c6+d5, French e6+d5, QGD e6+d5).
- Don't accept the Queen's Gambit as Black: 2...dxc4 3.e4 concedes the whole centre. He calls it known-better-for-White and cites ~56% White (p.58, 63) — (verify: engine).
- Mirroring is losing-by-a-tempo: "if Black copies White to the end, White mates one move before Black" (p.57).
- Cited sample: 1...e5 51% White over 62M games at ≤1600, 1...c6 47% over ~10M (p.62) — (verify: engine; 2022 data).
- Set-up cost: auto-pilot, missed early threats, same position forever, passivity (counter-puncher, not aggressor).

## Ch 4 — Endgames I: the three must-know mates (p.68–81)
- **Ladder mate** (2 heavy pieces, any two of Q/Q, Q/R, R/R): alternate checking and cutting-off, each rung driving the king to the nearest edge (p.68–70).
- Rook ladder: keep both rooks ≥2 ranks away — rooks do not defend each other diagonally, so the king eats a too-close rook (p.70–71).
- **K+Q mate** (p.71–74): no checks until the last; queen holds "knight opposition" and copycats the king's move, shrinking the box; leave the king two corner squares; walk the king up; mate with the queen defended. Playing the final knight-opposition move = stalemate. Worst case 10 moves (matches tablebase; verify: engine).
- **K+R mate** (p.74–77): rook can't trap alone → own king takes knight opposition, rook cuts a file; when Black is forced into direct opposition, check and shrink the box; if Black attacks the rook, send it to the far end of the file; if Black is about to be forced into opposition, waste a rook tempo (don't step into opposition yourself). Max 16 moves (tablebase, not stated in book — verify: engine).
- With one piece: only K+Q, K+R and K+P win. K+B, K+N and K+2N cannot *force* mate (p.79).
- Converting material is a separate skill from winning material: "material is important, but the game ends only with checkmate" (his 59-points-down mate position, p.80).

## Ch 5 — Endgames II: middlegame mates (p.83–98)
- **Solo acts** (one attacker): back-rank (rook/queen; defender's own pawns trap the king → make **luft** with h3/h6), queen diagonal (Fool's-type; a queen's diagonal reach beats a rook's), smothered (knight; king buried in its own pieces).
- **Two-piece mates** hang on a **battery** (two pieces one line, front piece protected from behind): Q+B, Q+R, Q+Q. Q+N can't battery but converges from two angles; R+B mates on the back rank with the bishop covering luft; B+N minor-piece mate.
- Standard finish: queen crashes onto a defended square (g7/b7/h7/f7), the king can't recapture because of the supporting bishop/knight, escape squares already covered (p.88).
- First appearance of **removing the defender**: Rxf5 sac to deflect the f6 knight, then Qg7# (p.92–93).
- Method for mate in 2–3: "if I had two or three moves in a row, where would the queen go?" then find the most forcing route — checks make replies predictable (p.93–94).
- Recurring geometry: bishop raking the long diagonal, queen check to force the king onto it, queen lands (Qh4–Qh8).

## Ch 6 — Endgames III: draws (p.100–112)
- Five draw routes: agreement, threefold repetition, stalemate, 50-move rule, insufficient material.
- Amateur reality: ~4% of 220M sub-master Lichess games drawn vs 43% of master games (p.102) — (verify: stats). Learn draw-rescue because it never happens by accident.
- Repetition: perpetual check is a legitimate save; when winning, check for the opponent's perpetual before grabbing.
- Stalemate is the main self-inflicted draw: count the enemy king's legal moves *before* any capture; two queens/two rooks stalemate easily; prefer checking moves while mopping up (his Rosen blitz game, p.107–108).
- 50-move: 50 moves each with no capture and no pawn move; online auto-counted (p.108–109). Threefold is a *claim*; fivefold is automatic, and there is a 75-move automatic rule — neither nuance is in the book (verify: rules).
- Insufficient material: K v K, K+B v K, K+N v K, K+B v K+B. A pawn is never insufficient (it can promote). The book calls K+2N v K a draw (p.79) — true only as "no forced mate"; FIDE does not end the game there, mate is possible with cooperation (verify: rules).

## Ch 7 — Attacking, defending, capturing; first tactics (p.113–128)
- **Vision**: every piece sees own pieces, enemy pieces and empty squares. Max sight from the centre: Q 27, R 14 (from any square), B 13, N 8 ("octopus knight"), corner N 2. Fewer "seen" squares than expected = blockers, own pieces included.
- **Seeing ≠ attacking**: attack = you would win material by capturing (undefended, or attacked by something cheaper). A piece defended by the king can be seen but not attacked; a knight attacking a queen is an attack even though the knight hangs.
- Four defences, ranked by usefulness: **move it** (to a better square / with a threat) → **capture the attacker** (even or better trade) → **protect it** (with a piece that improves) → **block** (best when the blocker also attacks).
- **Fork**: one piece, two targets; strongest as a check, or by a knight (nothing attacks the knight in return); "family fork" = K+Q+R. Before playing it ask where the attacked piece will go and whether target two is really defended (p.120–123).
- **Pin**: absolute (to king; illegal to move) vs relative (to Q/R; legal but loses material). Then **pile up** on the pinned piece — extra pawn/knight attack (p.124). Blocking can pin yourself (relates to defensive resource #4).
- **Skewer**: attack the bigger piece in front, win the one behind; usually a check to the king with Q/R on the same line.
- **Discovered attack / check**: mover and the piece behind each create a threat; the discovered check version is the most forcing (every legal reply is a king move).
- Anti-patterns: "attacking" an equal piece that attacks back (Re1 vs Re8) — that's a trade, not a threat; and "never play a move hoping your opponent won't notice" (p.120).

## Ch 8 — Beginner strategy: weakness, space, open/closed (p.130–141)
- **Weakness** = piece, square or area defended 0–1 times. Scan every move: "what is undefended?" Remember pawns defend diagonally, so a knight sitting between enemy pawns is often loose.
- Square-weakness test: (1) defenders, (2) are the neighbouring enemy pawns on the opposite colour? Pawns only guard squares of their own colour, so pawns on light squares leave dark "Swiss cheese" holes (p.132–134).
- Exploitation is tactical even when discovery is strategic: pin the loose knight, pile up, fork both loose pieces.
- **Space** = squares you control in the opponent's four ranks. Count it. More space = more mobility, fewer squares for the enemy; his opening example 8–2 after four moves (p.136).
- If you have space: don't trade the pieces/pawns that hold it (14–2 collapses to 3–2 once the heavy pieces go, p.137–138). If you lack space: trade the constrictors and push pawn breaks.
- Open/closed is decided only by the pawns. Open = open lines = bishops and long-range pieces; closed = knights, manoeuvring, flank pawn storms. Neither is better — decide which you want and whether the trade-off suits *your* pieces (p.138–139).

## Ch 9 — How to Learn Openings (p.143–150)
- One first move, repeated. Depth beats breadth (his boxing analogy: switching stance every session teaches nothing).
- d4 is the easier on-ramp here: the London is nearly universal. e4 gives more variety but needs a separate plan for ...e5, ...c5, ...e6, ...c6, ...d5, ...Nf6.
- As Black, prepare for e4, d4, Nf3 (Réti), c4 (English). Book: e4 ≈2.5× d4, both ≈90–95% of games (p.182).
- Off-main-line choices are a practical edge: 1.e4 e5 2.Nc3 reached ~3M times vs ~35M for 2.Nf3 (p.149).
- Study tools: database win rates, engine, and your own losses. "What works for grandmasters often isn't what works for beginners" — don't memorise a 41-move Najdorf main line (p.148).
- Openings are training wheels: they teach principles and get you to a playable middlegame, not an end in themselves.

## Ch 10 — White Repertoire: London, Vienna, Alapin (p.152–181)
- **London**: 1.d4 d5 2.Bf4 (or 2.Nf3 then Bf4); plan e3, c3, Bd3, Nd2/Nf3, O‑O, pyramid c3‑d4‑e3, knight to e5, rook lift. 2...c5 → 3.c3, then recapture with c/e pawn. Black's ...Qb6 hits b2 (p.153–160).
- 1.d4 e5 = **Englund**: take on e5, develop, but learn the ...Qb4+/...Nc6 traps — "you can lose your queen" (p.155–157).
- **Vienna**: 1.e4 e5 2.Nc3. 2...Nf6 3.f4! **Vienna Gambit**; 3...exf4 4.e5 forces the knight back, 5.Nf3 stops ...Qh4+, 6.d4 hits f4 — two developed pieces vs none (p.162–168). Second idea: 2...Nc6 3.Bc4 Bc5 4.Qg4 (attack g7, trap... R). Book cites 64%/63% White — (verify: engine; modern theory is roughly balanced).
- **Alapin** vs the Sicilian: 1.e4 c5 2.c3, then d4. Black's main replies ...Nc6 (~53%) and ...d6. Claim: it "removes 90% of the opponent's Sicilian study" (p.173).
- vs French and Caro-Kann: **Advance** (e5) to grab space and cramp Black; expect ...c5 and ...f6 breaks.
- Recommendation: London for d4 players; Vienna + Alapin for e4 players. Vienna ideas do not work against the Sicilian (p.172).

## Ch 11 — Black Repertoire: Scandinavian, Caro-Kann, QGD, setups (p.182–191)
- **Scandinavian** 1.e4 d5 2.exd5 Qxd5 3.Nc3 Qa5, ...c6 as the queen's escape hatch, then natural development. Forcing by design: White must answer move 1. Risk: the exposed queen. Book: "no way to punish it; would take 15–20 moves of theory" — (verify: engine; 3.Nc3 gives White a small edge).
- **Caro-Kann** 1.e4 c6 2.d4 d5: vs 3.e5 **...c5!** (pawn sac to undermine d4; his claim: already >50% for Black — verify: engine); vs 3.Nc3 dxe4 then ...Nf6 trade; Exchange 3.exd5 cxd5 = normal development.
- **QGD** 1.d4 d5 2.c4 e6 3.Nc3 Nf6; the blocked light bishop goes to b7 via ...b6; ...Be7, O‑O. This "c+d pawns supported by b+e" shell is Black's standard against every non-e4 first move (p.188–189).
- **Setups**: KID/Pirc ...d6/...g6/...Bg7/...Nf6/O‑O — ...d6 stops e5 hitting the f6 knight (p.190); Dutch ...f5 (never vs e4), Leningrad = ...g6, ...Bg7, ...f5; the ...e6/...Be7 Dutch gives a safer king but a boxed bishop.
- Choose and repeat one system per White first move; setups cost study time but teach less.

## Ch 12 — Gambits (p.193–234)
- Definition: early material sacrifice (usually a pawn) for development, centre, lines, or a quick knockout. Accept or decline — know both. Most are not forced wins.
- White (≈90% start 1.e4): **King's Gambit** 1.e4 e5 2.f4 exf4 3.Nf3 (stops ...Qh4+) with d4 and Bxf4 to follow; **Danish** 1.e4 e5 2.d4 exd4 3.c3 dxc3 4.Bc4 then Bxb2 — two pawns down, both bishops on the long diagonal, Black undeveloped; **Smith-Morra** 1.e4 c5 2.d4 cxd4 3.c3.
- The Queen's Gambit "is hardly a gambit" — c4 is the main move and QGA is not risky for White (p.215–217).
- Black gambits are traps: **Blackburne Shilling** 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nd4 4.Nxe5 Qg5 5.Nxf7 Qxg2 6.Rf1 Qxe4+ 7.Be2 Nf3# (refuted by 4.Nxd4); **Englund** 1.d4 e5 2.dxe5 Nc6 3.Nf3 Qe7 4.Bf4 Qb4+ (triple attack) → ...Qxb2/...Bb4 pin/...Qc1#.
- Asymmetry: White gambits buy development and a lead; Black gambits "either win or lose" (p.218). Sprinkle, don't live on them.
- Anti-pattern for a 1100 player: grabbing every offered pawn. Run CCA before "free pawn?".

## Ch 13 — Intermediate Endgames (p.235–251)
- Solved (theoretical) vs practical endgames; result = material + activity + weaknesses + zugzwang + domination + passed pawns (p.236).
- **Square rule**: side = squares from pawn to promotion; defender's king inside the square and to move → it catches the pawn (p.236–237).
- K+P: defender steps straight back, then follows; **opposition** decides. Attacker's king in front + defender to move = win; you to move = draw. The standard winning method needs a b–g file; a/h pawns draw once the defender reaches the corner — (verify: engine; a rook-pawn still wins if the defender is cut off).
- Multi-pawn: **outside passed pawn** as decoy drags the enemy king; **two weaknesses** = cannot cover both (p.240–241).
- N endgames: symmetrical clusters = draw; outside passer wins. N v B: bishop dominates a knight (domination, p.242); a knight dominates a bishop if every own pawn sits on the bishop's colour (p.242–243).
- Bishop endgames: **opposite colours** = drawn even 1–2 pawns down (sac the bishop for the last pawn); **same colour**: own pawns on the opposite colour, freeze his, activate the king — Carlsen–Firouzja 2021 (p.244–245).
- Rook endgames: cut the king off (denies it 52 of 64 squares, p.245), escort with the king, rook behind the passer; **Philidor** (rook to 6th, then back-rank checks) draws R+P v R; same-side pawns = draw, scattered = win (p.245–247).
- Queen endgames: Q v P — queen in front of the pawn, then bring the king; wins on b/d/e/g, draws on a/c/f/h (stalemate geometry); Q+P — perpetual check is the equaliser, keep the king sheltered (p.247–249).

## Ch 14 — Intermediate Tactics: the CCA Ladder (p.252–265)
- Start from pattern recognition and run **CCA** on every move (checks → captures → attacks), for the opponent too. Forcing moves limit replies, which is what makes calculation possible.
- When several checks exist, calculate the one leaving fewest replies first. "Most forcing" is a starting point, not an answer.
- **Danger levels**: a bigger threat may be ignored — play the stronger check even while a piece hangs (p.255).
- Mate in 2–3: picture the final position, then force it with checks. Ne6 (only reply Kc8) → Qc7#; in the mate-in-3 every White move has to be a check or Black mates first (p.253–256).
- **Winning material via CCA**: Bxc6, recapture, then Rd6 forks bishop and knight (p.257–258).
- **Removing the defender**: attack the single guard of the mating square (g5 hitting the knight that covers h7), p.258–259.
- **Zwischenzug**: a forcing in-between move before the expected recapture (Bxd7+ then Nxd4; Nxc6 hitting the queen before Bxf2), p.259–260.
- **Discovered attack**: 1.d5+ (French, Milner-Barry) — the pawn's move reveals the bishop's hit on the rook; the check is what makes it work (p.261).
- **Sacrifice / deflection / attraction**: give material to drag the defender off the square — Bxc5 (pin) deflecting the queen from f7, Rh8+ Kxh8 Qh7# (p.262–264).
- Prescription: 1,000+ puzzles, not 100 (p.265).

## Ch 15 — Intermediate Strategy, Piece by Piece (p.267–329)
- **Pawns**: structure is the position; learn the ideal structure of your openings. **Breaks** (c5 vs the London, ...c5/...f6 vs the Caro Advance) are how you contest space. **Complexes**: count pawns per colour — 6 of 7 on light = strong light squares, holes on dark; then trade the bishop whose colour you have abandoned (p.269–271).
- Pawn vocabulary: islands/clusters → **majorities** (a queenside majority is an endgame plan); **isolated** (good with pieces, bad once blockaded); **backwards** (no pawn defender, immobile); **doubled** (not automatically weak — opens lines, guards squares); **chains** (c3‑d4‑e5) and **pawn storms** (opposite-side castling only); **blockade**; **counterplay** (p.277–284).
- **Bishops v knights**: nominal 3–3; Fischer and Kasparov put the bishop at 3.15–3.25 (p.285). Bishop: 13 squares from centre, crosses the board in one move, wants open lines, sees only half the board. Knight: 8 squares, hops, outposts, forks, better in closed positions, needs to be near the action. Bishop pair gains as the board clears; don't give bishop for knight without a reason ("bad 7 times out of 10", p.327). **Outposts** (protected, no enemy pawn can attack) favour knights; pawns go on the opposite colour to the enemy bishop.
- **Rooks**: 14 squares from anywhere, corner included; come after development (~move 10); take an open file, double on a file or on the 7th ("buzz saw"), **rook lift** (e3–g3), flank-pawn push to open a file; **relative value** — a rook that sees nothing is not a 5-point rook (Rxf6 sac to open the king, p.303).
- **Queen**: 27 squares, needs a cast; batteries with rook and bishop; **Q+N is the most dangerous pair** (no battery possible, so they hit from different angles); fork-with-check is her signature; keep her attacking, not boxed in defending; check her safety every move as you do the king's (p.304–309).
- **Trade table** (p.313): trade if (a) ahead in material → simplify; (b) you gain structure, a weakness, king exposure, or swap a bad piece for a good one; (c) you are under attack and removing attackers saves you. Don't trade if (a) behind in material (fewer pieces = fewer chances); (b) it's a good piece for a bad one (Bxb8 in the London) even though it's "3 for 3"; (c) it ends your own attack.
- **Keeping the tension**: don't capture just because you can (Scotch knights, Semi-Slav c4/d5); "do not trade unless you can say out loud what the trade buys" (p.311–313).
- **Checklist** (p.319–325): 1. What does my opponent want? 2. CCA for me. 3. Evaluate each candidate. 4. If nothing forces: improve — better square, more space, pressure on a loose piece. His three confessions: castling into the a5‑b4 pawn storm, Rb4 trapped by ...Rb8/...Bf8, missing the opponent's check.

## Key Terms & Drill Order (p.330–334)
- Book glossary worth knowing by name: attack/defend, battery, blockade, counterplay, danger levels, deflection, discovered attack/check, exchange up/down, fianchetto, forced checkmate, golden moves, keeping the tension, king/knight opposition, luft, outpost, passed pawn, pawn chain/break/complex, perpetual check, removal of the defender, rook lift, sacrifice, skewer, space, tempo, weakness, zugzwang, zwischenzug.
- Drill order he implies: 3-piece mates → ladder/K+Q/K+R → solo-act + two-piece mate patterns → the four defences → fork/pin/skewer/discovered → CCA on every move → 1,000 puzzles → trade evaluation → the full checklist.
- Flagged for engine truth-check: Vienna win-rate claims, Caro Advance ...c5 eval, Scandinavian "unpunishable", K+2N v K status, and the two conflicting e4/d4 popularity figures (verify: engine).
