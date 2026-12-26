# 93 — Player profile (TEMPLATE — fill from the profiling pipeline)

Copy this file once per student (e.g. `93-player-profile.md`), run the pipeline in `94`,
and fill every `<...>`. **Every number must name its sample and its depth.** Replace or
delete this template only in the copy — keep the template for the next profile.

## Evidence base

- Account: `<chess.com username>` · `<N>` rapid games, `<first>` → `<last>` ·
  time controls: `<...>`
- All `<N>` rapid games screened at depth `<12>`; `<M>` instructive games deep-analysed
  at depth `<20–22>` (Selection rules in `94`.)
- Output files: `~/.hermes/chess/analysis/` (`screen.jsonl`, `deep*/`, `aggregate.json`)

## 1. Baseline

- Rating path: `<...>` (best `<...>`) · results `<W / L / D>`
- Accuracy (all, depth `<d>`): mean `<..>` / median `<..>`; opponent `<..>`
- By outcome: W `<..>` · D `<..>` · L `<..>`
- Colour: White `<..>` · Black `<..>` (score)
- Time control: `<10+0 vs 15+10>`: games, score, accuracy, blunders/game
- Average game length `<..>` plies; terminations `<...>`

## 2. Time usage

- Seconds per move: opening `<..>` · middlegame `<..>` · endgame `<..>`
- Clock at the end (median), share of games under 60 s
- Blunder rate under 60 s vs overall
- Timeouts: `<N>` lost on time (`<x>%` of losses), `<N>` won on time

## 3. Phase by phase

| Phase | Accuracy | Blunders / 100 own moves |
|---|---|---|
| Opening | | |
| Middlegame | | |
| Endgame | | |

- Error % (mistake + blunder) by 10-move band: `<table>`
- Accuracy by outcome and phase

## 4. Openings — as actually played

- White: first move(s) and share; replies faced and score per reply
- Black: replies to 1.e4 and 1.d4; openings and scores
- Most frequent exact line and score
- Weakest families (small samples flagged)

## 5. How games are won and lost

- Conversion: reached +3 `<N>` games → won `<N>` (`<x>%`)
- Comebacks: reached −3 `<N>` → won `<N>` (`<x>%`)
- Opponent blunders: `<N>`, capitalised `<x>%`
- Blunder rate right after an opponent blunder vs base rate
- Punishment rate: share of own blunders punished on the next move

## 6. Blunder profile

- Blunders / mistakes / inaccuracies per game (depth `<d>`)
- Median severity (win% drop); share > 50 % drop
- 5–10 dated examples: position (FEN or game link), the move played, the better move,
  the idea (one line each)
- Classification: missed opponent threat · bad trade · king safety · opening · time

## 7. Strengths (tell the student)

1. `<...>`
2. `<...>`
3. `<...>`

## 8. Weaknesses, ranked by rating points

1. `<...>` — evidence `<...>`
2. `<...>`
3. `<...>`

## 9. Map to the curriculum (`96`)

- Lessons to prioritise: `<ids>`
- Lessons that can be light/fast: `<ids>`
- Practice-game recommendation: time control `<...>`

## 10. Caveats

- Sample size, selection bias, depth used, mixed-depth totals, anything unverified.
