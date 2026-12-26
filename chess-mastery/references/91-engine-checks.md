# Engine checks — modern verdicts on the books' claims

How the books were fact-checked and where old theory still bites. Every reference file marks
uncertain claims with `(verify: engine)` / `(verify: tablebase)`; this file collects the
verdicts already measured and the recipe to produce more. Engine: **Stockfish** (`$STOCKFISH`, or `stockfish` on PATH); evaluator: `scripts/analyze_game.py`
(python-chess 2.x).

## Rule of use

- Evals are **depth-dependent and noisy**: quote depth with the number; re-run deeper before
  contradicting a book. Anything within ±0.3 is noise in practical terms.
- A `(verify: engine)` flag means the book's claim is *not yet* checked — check before teaching it.
- Endgames: use tablebase logic (7-man) via Stockfish Syzygy if a concrete position matters;
  "dreaming" positions in the books (2N v K+P, Q v R) need the actual FEN before judging.
- The older the book, the more its annotations need the engine: Alekhine/Tal/Nezhmetdinov
  `!` marks are hypotheses. Nunn's Batsford notes (see `04-alekhine-best-games.md`) already
  apply this to Alekhine — use them first.

## Opening checks — Stockfish 19, single key position, White POV, cp

Measured 2026-12-26. "+" = White better, "−" = White worse.

| Line | Depth 18 | Depth 22 |
|---|---|---|
| Ruy Lopez 3.Bb5 | +0.32 | |
| Italian 3.Bc4 Bc5 | +0.13 | |
| Scotch 3.d4 | +0.09 | |
| Sicilian 1.e4 c5 | +0.38 | |
| Najdorf 5...a6 | +0.33 | |
| French 1...e6 | +0.38 | |
| Caro-Kann 1...c6 | +0.30 | |
| Scandinavian 2...Qxd5 | +0.75 | +0.70 (3.Nc3 Qa5) |
| QGA 2...dxc4 | +0.31 | |
| QGD 2...e6 | +0.22 | |
| KID 1...Nf6 2.c4 g6 | +0.25 | |
| Nimzo 3...Bb4 | +0.19 | |
| Alekhine's Defence 1...Nf6 | +0.71 | +0.58 (2.e5 Nd5 3.d4 d6 4.Nf3) |
| London 2.Bf4 | +0.06 | +0.11 (2...Nf6 3.e3) |
| Vienna 2.Nc3 | +0.02 | +0.07 (2...Nf6) |
| King's Gambit accepted 2...exf4 | −0.60 | −0.61 (3.Nf3) |
| Danish 3.c3 | −0.25 | −0.40 (accepted 4.Bc4) |
| Smith-Morra 3.c3 | −0.24 | −0.19 (4.Nxc3) |

What this means for a ~1100 player (the books' lines sorted by soundness):

- **Sound, playable:** Ruy/Italian/Scotch, Sicilian, Najdorf, French, Caro, QGD/QGA, KID,
  Nimzo, London, Vienna — all within a third of a pawn.
- **Conceding edges but not losing:** Scandinavian (+0.7), Alekhine's Defence (+0.6) — fine
  as surprise weapons at club level; objectively White is a bit better.
- **Gambit territory:** King's Gambit accepted is objectively bad for White; Danish and
  Smith-Morra ~a third to half a pawn down. Rozman's own advice ("sprinkle, don't live on
  them; run CCA before grabbing a pawn") is the right frame.

## Book claims already flagged for checking

- Capablanca: bishop "worth more than three pawns", knight rarely; 2N v K+P as a win "under
  certain conditions"; 50-move budgets in Q v R and K+N+B; 1.f6? vs 1.Rc7+ (Marshall–Rosenthal);
  "no attack without two of the four centre squares" — all in `02-capablanca-fundamentals.md`.
- Rozman: Vienna win-rate claims, Caro Advance ...c5 eval, Scandinavian "unpunishable",
  K+2N v K status, the conflicting e4/d4 popularity stats — `01-rozman-how-to-win.md`.
- Nunn's corrections to Alekhine (Reti 1925 draw, Hastings 1922, Selezniev 1921, Grünfeld
  1923, Maroczy 1930, Junge 1942, Fine 1937) — `04-alekhine-best-games.md`.
- Nezhmetdinov: five sacrifice lines the book itself treats as suspect —
  `06-nezhmetdinov-super-nezh.md` (trust-level note).

## Recipe to check a claim

```bash
# one position: FEN → score (White POV)
/usr/bin/python3 - <<'EOF'
import chess, chess.engine
b = chess.Board("FEN here")
import os
e = chess.engine.SimpleEngine.popen_uci(os.environ.get("STOCKFISH", "stockfish"))
info = e.analyse(b, chess.engine.Limit(depth=22))
print(info["score"].white(), info.get("pv", [])[:6])
e.quit()
EOF
```

- Whole game: `scripts/analyze_game.py --games <json|pgn> --depth 16`
  (accuracy both sides + ranked mistakes with the engine's better move).
- Tablebase endgames: `chess.syzygy` (needs the .rtbw/.rtbz files; not installed) — or ask
  Stockfish with `SyzygyPath` set when tables are present.
