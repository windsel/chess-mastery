# 94 — Batch game profiling pipeline (screen → select → deep → profile)

How to turn a full game archive into a player profile with Stockfish. Uses the scripts in
`scripts/profile/` (`rapid_lib.py`, `screen.py`, `select.py`, `deep.py`, `aggregate.py`,
`stats2.py`, `moments.py`). Working directory convention:

```
~/.hermes/chess/
  data/games-YYYY-MM.json      # game archive (see "Import games" below)
  analysis/screen.jsonl        # all games screened at depth 12
  analysis/selected.json       # the instructive subset (+ selected_reasons.json)
  analysis/deep/<uuid>.json    # per-ply record for the selected games
  analysis/aggregate.json      # aggregate report
```

Environment: `CHESS_USER` = the player's chess.com username (required), `CHESS_HOME`
(default `~/.hermes/chess`), `STOCKFISH` (default `stockfish` on PATH, e.g.
`~/.local/bin/stockfish`).

## Import games (chess.com, no login)

The chess.com public API (needs a browser-like User-Agent):

1. `https://api.chess.com/pub/player/<username>/games/archives` → JSON list of monthly URLs
2. each URL (`.../games/YYYY/MM`) → JSON list of games → save as
   `~/.hermes/chess/data/games-YYYY-MM.json` (the scripts read `g["pgn"]`, `g["time_class"]`,
   `g["uuid"]`, `g["end_time"]`, `g["accuracies"]`, `g["eco"]`, players' `rating`).

For Lichess: `https://lichess.org/api/games/user/<username>?max=...&pgn=true` (NDJSON/PGN) —
the pipeline's `parse_pgn` expects the chess.com JSON layout, so convert or adapt.

## When to use

- "analyse my games", "build a profile of my play", "what are my weaknesses / openings /
  time usage" over a whole archive (100+ games) — not a single-game review.
- Single-game reviews: `scripts/analyze_game.py --depth 14`.

## Procedure (commands run through the `terminal` tool)

1. `export CHESS_USER=<username> CHESS_HOME=~/.hermes/chess STOCKFISH=~/.local/bin/stockfish`
2. `screen.py --depth 12 --workers 9 --threads 2` → `analysis/screen.jsonl`:
   per game accuracy both sides, marks, ucp (eval) series, clocks, opening, termination.
   (~4 min for ~470 games.)
3. `select.py` → `analysis/selected.json` + `selected_reasons.json` — pick the ~100
   **most instructive** games (rules below).
4. `deep.py --depth 22 --workers 16 --threads 1 --hash 128` → `analysis/deep/<uuid>.json`
   per ply: SAN, phase, clock, cp before/after, loss, label, best move, MultiPV-3
   alternatives (MultiPV 3 fires only on moves losing ≥50 cp). Resumable (skips existing).
5. `aggregate.py`, `stats2.py`, `moments.py` → tables and top-moment lists.
6. Read the numbers, pick 8–15 dated example moments, write `93-player-profile.md`
   (template: `93-player-profile.md`). Pick the first lesson from `96` and note
   the priority map in `97-progress.md`.
7. **Repeat batches** (more games, or a full-archive re-analysis): keep `selected.json`,
   run a second selector that excludes it (`selected2.json`), run `deep.py --selected
   selected2.json --outdir deep2`, and add a `compare` script that prints batches + merged
   totals side by side. Append a numbered validation section to the profile (what
   replicated, what shifted) instead of rewriting earlier sections.

## Config decisions that matter

- **Depth: 20–22 for deep passes, never 25.** Depth 25 flags mistakes a ~1100 player
  cannot act on. Use 12–14 for screening/single-game. Depth changes the marks: the same
  games give ~3.3 blunders/game at depth 20 vs ~4.3 at 22 — always quote the depth with a
  blunder count.
- **Parallelism: many workers × 1 thread beats few × 4 threads** at the same depth
  (measured ~2× wall-clock: 16×1 did 7 800 plies at depth 22 in ~60 min). Rule:
  `workers = cores - 4`, `Threads = 1`, `Hash 128` per engine.
- **Selection = most instructive, not most recent.** Pick from the WHOLE pool:
  top collapses (had +3 and didn't win), top comebacks (was −3 and won/drew), blunder-heavy
  (marks by count), longest games (endgames), shortest losses (opening disasters), time
  scrambles (flag / won on time), clean wins (model games), wins vs higher-rated, one per
  common opening family, rest a deterministic date-stratified fill. Record the reason per
  uuid in `selected_reasons.json`.
- **Two-tier accuracy:** screen every game at low depth for base rates; deep-analyse a
  chosen 100. Never quote the deep sample's phase/marks percentages as the player's base
  rate — the sample is deliberately skewed to instructive games. **Say which sample a
  number is from.**
- **A selected sample is for examples, not for rates.** Selection over-samples collapses
  and comebacks, which drags conversion, opponent-blunder capture and the score split by
  time control. If the whole archive is deep-analysed, quote the full-set rates.
- **The residual after selection is not a control group.** The games left over are usually
  the cleanest (use them as model games, not as a baseline).

## Pitfalls

- **Mover-POV sign bug:** loss is from the MOVER's view: `before = cps[i] if mover_white
  else -cps[i]`. Writing `if mover_white == me_white` flips every move for one colour and
  yields absurd per-colour accuracy (one colour ~86, the other ~99). Smoke test after any
  change: mean accuracy White vs Black should be close.
- **python-chess 2.1:** `ChildNode` has `.comments` (a list), not `.comment`; call
  `board.san(move)` BEFORE `board.push(move)`; score via `.score(mate_score=10000)`.
- **Mate scores swamp rankings:** clamp loss to ±1 500 cp or rank by win% drop
  (`win_pct(cp_before) - win_pct(cp_after)`), else a missed mate shows "-106.78".
- **Clocks:** in PGN comments `[%clk h:mm:ss.s]`; parse per move; time spent = previous own
  clock − new clock (+ increment from `TimeControl`); flag timeouts via `Termination`
  containing "on time".
- **Phase definition used:** opening = ply ≤ 24; endgame when total non-pawn value ≤ 20 or
  queens off; else middlegame. Keep it stable across runs.
- **Thresholds:** blunder ≥ 250 cp, mistake ≥ 100, inaccuracy ≥ 50 (deep). Quote the depth
  with the number.
- **Comparisons across depths:** depth changes the absolute counts, and also derived rates
  whose denominator depends on an eval threshold (conversion from +3 read 46 % at depth 22
  vs 68 % at depth 20 on the same games, because deeper search reveals more positions that
  cross +3). Never compare threshold-defined rates computed at different depths.
- **Cloning a selector by string replace:** a blind `.replace("selected2.json",
  "selected3.json")` also rewrites the line that READS the previous batch list. `prev`
  must be the UNION of every earlier `selected*.json`.
- If a deep run is killed mid-way nothing is lost: per-game files are written on completion
  and `deep.py` resumes. Poll progress with `ls deepN | wc -l`.
- **"Analysis checked by Fritz 6.0" / engine-era books:** still verify lines before quoting.

## What the profile should say (short list)

- accuracy by phase, by outcome, by time control; error % by 10-move band
- openings actually played (White / Black; replies faced; scores)
- conversion (reached +3 → won), comebacks (−3 → won), opponent-blunder capture rate
- blunder profile: per game, severity, dated examples, classification
- time usage: seconds per move, clock at the end, blunders under 60 s, timeouts
- 3–6 strengths and 3–6 ranked weaknesses, each with a number; a map to `96` lessons
