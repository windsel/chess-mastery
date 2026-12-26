# 02 — Capablanca, *Chess Fundamentals* (1921; 1934 preface)

> **Standalone:** everything needed to teach this material is stated in this file. Page numbers are provenance from the printed book, not a lookup you have to make.

Rules as defaults, in the book's own words where the wording matters. The 1934 preface (p. iii) is the thesis: "the tactics may change but the strategic fundamental principles are always the same" — hypermodern theory is those principles through new tactics.

**Extraction gap:** diagrams and game scores were lost (pp. 45–61 are image-only). Numbered "Examples" are cross-referenced in the prose but their move lists are gone — rebuild any line on a board before quoting it (verify: engine). Page refs are the book's own numbering.

## Ch1 — First Principles (p. 1–11)

- **Mates (p. 1–2):** learn these first "to familiarize himself with the power of the pieces". R+K: king to "the last line of any side", 11 moves in the specimen, "< twenty" always. 2B: edge *and* corner, 14 moves, "< thirty", mind stalemate. Q: "< ten", same method. The king's cooperation is always needed; "at least two Rooks" to mate without it.
- **K+P (p. 3–4):** king in front of the pawn with one square between; enemy king directly in front → "the game cannot be won". Method: "advance the King as far as is compatible with the safety of the pawn and never to advance the pawn until it is essential to its own safety."
- **2v1 / 3v2 (p. 4–5):** advance the pawn "that has no pawn opposing it"; pawns on both wings → "act immediately on the side where you have the superior forces."
- **Combinations (p. 6–7):** show one threat, hide the real one — Black answers the supposed 2.Qh6/mate on g7 with 1...Re8 (threatening 2...Re1#), and White uncovers the decisive threat instead. "The danger of advancing the g-pawn one square, after having castled on that side." Rook for knight only with "compensation immediately". Every example rests on "the proper coordination of the pieces" massed on "a weak point".
- **Values (p. 8):** B = N in theory, but "the Bishop will prove the more valuable piece in most cases"; 2B > 2N "almost always"; B > N against pawns; R+B > R+N; "a Queen and a Knight may be stronger than a Queen and a Bishop". "A Bishop will often be worth more than three pawns, but a Knight very seldom so" (verify: engine). R ≈ minor + 2P; 2R slightly > Q. Knight weakens and rook strengthens as pieces come off. King: defender in the middlegame, attacker in the ending.
- **Opening (p. 9):** develop fast; 1.e4/1.d4 "must be the best" (open Q and B lines). Seven moves completed development, "eight should be enough", 10–12 exceptional. "No piece should be moved more than once" before development is complete "unless it is essential in order to obtain either material advantage or to secure freedom of action." Knights before bishops; rook-pawn moves (a3/h3) instead of development are the beginner's disease. Bxc6 costs Black a bishop for a knight, but "as a compensation he has isolated White's a-pawn and doubled a pawn" — which the book calls rather good for White, the doubled pawn pointing at the centre, plus d4 control and the initiative.
- **Centre (p. 9–10):** e4/e5/d4/d5; "no violent attack can succeed without controlling at least two of these squares"; centre control "invariably ensures the initiative". Castling may be delayed (p. 10) (verify: engine).
- **Traps (p. 11):** "the type given above is the most common" — diagram lost in extraction.

## Ch2 — Endgame Principles (p. 12–21)

- **Cardinal principle (p. 12): "A unit that holds two."** Advance the pawn with no enemy pawn in front (1.b4 draws); play 1.a4? and 1...a5 lets one pawn hold two → Black wins. "The student cannot lay too much stress on this principle... one of the principal weapons in the hands of a master." Generalises to any blockader that stops more than it costs.
- **Classical ending (p. 12–13):** defender keeps the h2 pawn at home — advancing it only helps. Attacker: king to h3 with pawns intact first; at the end "it is essential... that Black may be able to advance his rearmost pawn one or two squares". Book's method: split into stages, state the point of each.
- **Passed pawn (p. 13):** with three or more pawns opposed, "the way of obtaining a passed pawn is to advance the centre pawn."
- **Counting (p. 14):** count the enemy king's arrival first, then which pawn queens first; the first queen takes the second. "Whoever moves first wins" in the specimen.
- **Opposition (p. 14–16):** force the enemy king to move and "make way". Close forms (front/diagonal/lateral) are one idea: kings on the same colour, one square between, "the player who has moved last has the opposition". General rule: same line with an **even** count of squares between → **the player to move** has it; "the proper way to begin is to move straight up." A pawn down still draws with it (p. 16); it governs nearly every K+P ending "except... where the pawn position in itself ensures the win."
- **Knight vs bishop (p. 16–19):** 2N cannot mate alone; with an enemy pawn they can (the pawn supplies a move, removes stalemate) — but that win needs the pawn stopped short of the Troitzky line (verify: engine). Worst bishop case: wrong-coloured rook pawn with the defending king in front — "absolutely worthless". A bishop can stalemate a knight, never the reverse. "The weaker the player the more terrible the Knight is to him."
- **Block position (p. 18):** the one case for the knight — all pawns on one wing, locked; with pawns on both wings the knight gains nothing.
- **Pawn colour rules:** with a bishop, keep pawns on the opposite colour to it; against an enemy bishop, keep pawns on its colour, especially king-supported passed pawns.
- **Bishop's advantage gradient:** one-wing pawns → draw; both wings → bishop better; unbalanced wings → bishop clearly better; passed pawns on both wings → "decided advantage".
- **Method:** king to the centre or toward the passed pawns, push "as far as is consistent with their safety"; "to give a fixed line of play would be folly... calculation by visualising the future positions is what will count."
- **K+N+B (p. 20):** mate only in a bishop-coloured corner; drive to the edge, then the corner; drill the king following up and "controlling the squares of the opposite colour of the Bishop by the combined action of the Knight and King". Book budgets 50 moves; tablebase max is 33 (verify: tablebase).
- **Q vs R (p. 20–21):** "one of the most difficult endings without pawns." Aim: "force the Black Rook away from the defending King" by reaching the standard position with the defender to move. Rook must not interpose at b8 (immediate mate); king must not reach a6 or c8. Key tools: long-range diagonal checks, queen and king on different lines. The book's 50-move counting rule (restart on exchange or pawn move) is superseded.

## Ch3 — Planning a Win in Middlegame Play (p. 22–24)

- Purpose: winning positions "from my own games... types... that may easily occur again"; "one cannot know too many" such positions.
- **§17 without knights (p. 22):** attacks by "Rooks and Bishops in combination with the Queen"; a knight and pawn down "must win quickly, if at all". Next position: Black's ...e4-e3 stopped the 1.Ra5 idea he feared (he would have met it with 1...Qf4+ and perpetual check), but White had "a more forceful move" and mates in three. Also: take material "before Black consolidates".
- **§18 knights prominent (p. 23):** two pawns down "must press on his attack"; the bishop sacrifice on the king "is typical, and the chance for it is of frequent occurrence."
- **§19 indirect attack (p. 24):** "the winning of a pawn among good players of even strength often means the winning of the game"; attacks aim at positions, pieces and pawns, not just kings. Test: exposed black king + undeveloped Q-rook; 1.Bc4 adequate, a better move "completely upsets" Black and wins a pawn. Ideal: pieces "thrown into action en masse" with "machine-like precision".

## Ch4 — General Theory (p. 25–31)

- **Initiative (p. 25):** the first move "means 'the initiative', and the initiative, other things being equal, is an advantage"; keep it, surrender it only for "some other advantage, material or positional"; to win you must "resume the initiative".
- **Attacks en masse (p. 25–26):** never attack the king "a outrance unless there is absolute certainty... since failure in such cases means disaster"; "the attack cannot be broken off, since in all such cases that means defeat"; "the last available piece" often decides. Anti-model: at St Petersburg 1914 "the simple move 1.Nxe5 would win, but White looks for complications and their beauties" — risky.
- **Threats (p. 26):** "always an advantage to threaten something, but such threats must be carried into effect only if something is to be gained immediately" — a held threat ties down the defence. Best manoeuvre: demonstrate on one wing, then "shift your forces quickly to the other side and break through".
- **Relinquishing (p. 27):** after taking material, "submit to the opponent's attack for a while, and once it has been repulsed... act quickly with all your forces".
- **Cutting off (p. 28):** cut a piece "from the scene of actual conflict" and "from that moment the game is won" — in practice "one more piece on one side than on the other", at no cost.
- **Motives (p. 30–31):** Thomas–Alexander, City of London CC 1919–20: Thomas's notes quoted, Capablanca criticising the *reason* for each move. Method lesson rather than a line lesson.

## Ch5 — Endgame Strategy (p. 32–39)

- Frame: Janowski (Example 53) — exchange accepted, a dangerous attack survived, the ending "not as simple as it at first appeared"; "had I been a weak end-game player the game would probably have ended in a draw." Morphy, Steinitz, Lasker "had no superiors in this department".
- **§26 attack from a different side (p. 32–34):** Capablanca–Kupchik, Havana 1913 — assets are the open file, the move, and united queenside pawns vs an isolated a-pawn; bring rooks forward so one can switch wings and "keep Black's Rooks from moving freely". Rule: "keep harassing the enemy; force him to use his big pieces to defend pawns... create another weakness somewhere else." Confession: with no material edge "a player... cannot afford to relax his attention even for one move."
- **§27 danger of a safe position (p. 34–35):** Marshall–Kupchik, Havana 1913 — Black, a pawn up in a "safe" position, "became exceedingly careless" and lost. A pawn up is not a result until the king is safe and the plan is concrete.
- **§28 rook + pawns (p. 35–36):** the commonest ending, yet "few have mastered them thoroughly." Marshall–Rosenthal, Manhattan CC 1909–10: "a simple win by 1.Rc7+", but 1.f6 gave a draw with "1...Rd6" (verify: engine). Look for the forcing rook move before the pawn push.
- **§29 two rooks + pawns (p. 36–38):** Black's waiting policy loses — "the best way to defend such positions is to assume the initiative". Plan vs a doubled, immobile c-pawn: freeze the queenside (...b6 → b4), K to e3, d4, then e5 or g4-g5, force an exchange and get "a clear passed pawn on the e-file". **"Keep freedom of manoeuvre while hampering your opponent."** The winner "always had a general strategical plan"; the loser "simply moved according to the needs of the moment."
- **§30 R+B+P vs R+N+P (p. 38–39):** Lasker–Marshall, 1907 Wch match, game 1: initiative + undeveloped queenside + "a Bishop in such a position is better than a Knight". Brute ...c5-c4 with ...Ba6+ versus the subtler rook-restraint plan of §28 — Black chose the subtle one.

## Ch6 — Further Openings and Middlegames (p. 40–44)

- **§31 pawns (p. 40):** backward c-pawn on an open file = target; a controlled square like c5 is an outpost that "could not be dislodged" — removing its piece means exchanging it. e/f/g pawns make "what is called a 'hole' at f6"; "such pawn formations invariably lead to disaster". French centre: White's e4+d4 attacks, Black's e6+d5 defends; White aims at f4-f5, Black at ...c5, ...cxd4 (after c3) and d4 — a centre attack to paralyse the king attack.
- **§31, pawn pairs and passed pawns (p. 40):** "Two or more pawns are strongest when they are in the same rank next to one another" (e4+d4, e5+d5), so which one goes to the fifth "often determines the course the game will follow". A passed pawn is "either very weak or very strong", grows as it advances, and "increases in strength as the number of pieces on the board diminishes."
- **§32 Ruy Lopez (p. 41–42):** after both knight and both bishop exchanges, Black's backward c-pawn that can never reach c5 is "theoretically lost, and in practice a first-class master will invariably win it" (Capablanca did, at Lodz, against a Salwe-led consulting team). Bind: 1.Qc3 forces ...Qd7, 1.Qa3 forces ...Qb7 — Black "can only move according to White's lead"; then f4, g4, ...f5, break through. "The power of the pawn at e5 is enormous... the pivot of all White's manoeuvres." Exercise style worth copying: give positions without the moves and make the student build the plan.
- **§33 hole (p. 42):** game vs Blanco (Example 52) — "the influence exercised by the different pieces posted in the hole" at e5; second illustration from Havana 1913. Occupying a hole turns a defect into a permanent outpost (§31 in reverse).

## Ch7 — Illustrative Games (p. 45–61)

- 14 games, "both lost and won, chosen so as to serve as illustrations of the general principles" — six are Capablanca losses, deliberately. Wins as White: Burn, Teichmann, Marshall, Janowski, Chajes (Games 7, 9–12); as Black: Mieses, Morrison, Marshall (8, 13, 14). Losses: 1 Marshall, 2 Rubinstein, 3 Janowski, 4 Znosko-Borovsky, 5 Lasker, 6 Chajes.
- **Scores and notes are not in this extraction** (pp. 45–61 image-only). Pull each game from a PGN source and check before teaching a move (verify: engine). Game 11 is the Janowski game cited in Ch5.

## Decision rules to carry forward

- **Free pawn:** advance the pawn with no enemy pawn in front of it; pushing the other lets one pawn hold two (p. 12).
- **K+P:** king in front with a gap; enemy king dead in front → draw; don't push until the king can no longer improve (p. 4).
- **Opposition:** same line, even count of squares between → the player to move owns it; odd count → the player who just moved owns it (p. 15).
- **Race:** count king-arrival, then pawn-arrival; the first queen takes the second (p. 14).
- **Trade pieces:** bishop when pawns are on both wings, passed pawns exist, or the position is open; knight only in a locked block with all pawns on one wing (p. 18). Two bishops over two knights "almost always" (p. 8).
- **Attack the king** only en masse, never outrange, never break off; hold a threat until executing it gains something immediately (p. 25–26).
- **Endgame plan:** tie the enemy's heavy pieces to pawn defence, keep your own free (p. 38).
- **Defence:** taking the initiative beats waiting; a "safe" pawn-up position with a passive attitude is how games are lost (p. 34, 37).
- **Structures:** avoid the backward c-pawn and the f6-type hole; c5/e5 is a permanent outpost for whoever controls it (p. 40, 42).
- **Coordination:** every tactic in the book is pieces massed on one weak point; without it the sacrifice fails (p. 7, 24).

## Drill order for a ~1100 player

- **K+P first (p. 3–4, 14–16):** free-pawn rule, opposition, counting. Ten bare-pawn positions before any tactic work; this is where club games are decided.
- **Rook endings (p. 35–38):** check the forcing rook move before the pawn push; keep the rook active; never coast on "I'm a pawn up".
- **Then damage control (p. 6, 9, 11):** no g3/h3 after castling, no rook-pawn moves instead of development, no piece moved twice before move 8, known opening traps.
- **Then exchange decisions (p. 8, 18):** use the bishop/knight gradient instead of material counting alone; ask "pawns on one wing or two?"
- **Then attack discipline (p. 24–26):** only attack with every piece, never break off, hold threats back; a won pawn at even strength is a win.

## Flags for the engine / modern rules

- Bishop worth "more than three pawns", knight rarely: context-dependent (verify: engine).
- 2N vs K+P as a win "under certain conditions": not automatic; needs the defending pawn blocked before the Troitzky line (verify: engine).
- 50-move rule in Q vs R and K+N+B: the book's budget; modern rule restarts only on a capture or pawn move, and the K+N+B maximum is 33 moves (verify: tablebase).
- 1.f6? vs 1.Rc7+ and 1...Rd6 (Marshall–Rosenthal): the position is not in the extraction, so the drawing line needs checking (verify: engine).
- "No attack without two of the four centre squares": a rough heuristic, not a theorem.
- Delay-castling example (p. 10): pre-engine lines, check concretely (verify: engine).
