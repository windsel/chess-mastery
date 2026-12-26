# 97 — Course progress (TEMPLATE)

Tracker for the 36-lesson curriculum in `96-curriculum.md`. **No calendar:** the student sets
the pace (`98` is a guide, not a schedule). One line per lesson. A lesson chat ends by filling
its row (date + verdict), the lesson record, adding one line under **Session log**; the deck
(`deck.py`) sets the review dates.

**Status values**: `—` not started · `doing` in progress · `done` · `review` (needs another pass).
**Where the student is**: first row that is not `done`.
**The order is the course; the profile tunes the emphasis** (`98` §8): a strong phase gets a
lighter pass, the flagged habits get more reps — the lesson rows below keep their order.

## Lessons (36)

| # | Lesson | Status | Date | Verdict / note |
|---|---|---|---|---|
| 1 | CCA: the scan | — | | |
| 2 | The fork | — | | |
| 3 | The pin | — | | |
| 4 | The skewer | — | | |
| 5 | Discovered attack | — | | |
| 6 | Removing the defender | — | | |
| 7 | Deflection & attraction | — | | |
| 8 | Zwischenzug | — | | |
| 9 | The four defences | — | | |
| 10 | Mating patterns | — | | |
| 11 | Three must-know mates | — | | |
| 12 | Draws | — | | |
| 13 | Square rule | — | | |
| 14 | Opposition | — | | |
| 15 | Free pawn / one holds two | — | | |
| 16 | Passed pawns & races | — | | |
| 17 | Rook endings | — | | |
| 18 | Bishop vs knight endings | — | | |
| 19 | Opening principles | — | | |
| 20 | Opening don'ts & traps | — | | |
| 21 | Black's principles | — | | |
| 22 | Italian Game plans | — | | |
| 23 | Caro-Kann plans | — | | |
| 24 | Building the repertoire | — | | |
| 25 | Weakness | — | | |
| 26 | Space | — | | |
| 27 | Open/closed, B vs N | — | | |
| 28 | Pawn structure | — | | |
| 29 | Good rooks & outposts | — | | |
| 30 | Trade table | — | | |
| 31 | Initiative & threats | — | | |
| 32 | Planning | — | | |
| 33 | Conversion | — | | |
| 34 | Defence | — | | |
| 35 | Checklist | — | | |
| 36 | EXAM — five positions from the student's games | — | | |

## Lesson record — one row per taught lesson

Filled at the debrief (`98` §3). **Warm-up** = due-queue score (`1/2`). **Practice** =
positions solved of the set (`5/8`). **Missed ids** = the deck ids that failed (back in the
queue tomorrow; lesson goes back to `doing`). **Teach-back** = the student's sentence, quoted.
**Class** = Euwe's a/b/c below.

| Date | Lesson | Warm-up | Practice | Missed ids | Teach-back (their words) | Class | Verdict |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — |

## Euwe error classes — running tally

Tag every blunder in a game review and every missed lesson position (`11`, `98` §2 rule 5).
The class picks the next lesson, so the tally is the diagnosis — not the move number.

| Class | What it is | Count | Points at |
|---|---|---|---|
| (a) aimless | a move played "in order to be moving" | 0 | L1, L35 |
| (b) material over development | grabbing/chasing at the cost of the army | 0 | L6, L7, L19–L20 |
| (c) tension–diagonal–king | dropping the tension, missing the open line, an unsafe king | 0 | L1, L10, L34 |

## Phase progress (no dates — just where the student is)

| Phase | Lessons | Status | Note |
|---|---|---|---|
| 1 — tactics | L1–L10 | — | |
| 2 — endgames | L11–L18 | — | |
| 3 — openings | L19–L24 | — | |
| 4 — strategy | L25–L32 | — | |
| 5 — putting it together | L33–L36 | — | |

## Review queue — the deck (`references/deck.json`)

The queue is data, not a table here. Open every lesson chat with
`python3 scripts/deck.py due` (2 positions) and record each attempt with
`deck.py result <id> pass|fail`. `deck.py stats` gives the counts, what is due and the
retention %. A fail sends the lesson back to `doing` (`98` §5).

## Euwe strand — the core 12 games (guess-the-move)

Games from `references/games/euwe-master-vs-amateur.pgn` (`Euwe G1` … `G25`). Method: cover the
master's move, guess, compare (Euwe p. xxxi). Tag the amateur's errors with Euwe's classes:
(a) aimless · (b) material over development · (c) tension–diagonal–king.

| Game | Order | Guess-the-move done | Error classes logged | Status |
|---|---|---|---|---|
| G3 | 1 | | | — |
| G7 | 2 | | | — |
| G19 | 3 | | | — |
| G1 | 4 | | | — |
| G25 | 5 | | | — |
| G15 | 6 | | | — |
| G10 | 7 | | | — |
| G11 | 8 | | | — |
| G13 | 9 | | | — |
| G23 | 10 | | | — |
| G24 | 11 | | | — |
| G2 | 12 | | | — |

## Chernev strand — *Logical Chess* (optional model games)

Games from `references/games/logical-chess-33-games.pgn` (`Logical Chess #01` … `#33`).

| Game | Guess-the-move done | Note |
|---|---|---|
| #1 | | |
| #4 | | |
| #12 | | |
| #21 | | |
| #24 | | |
| #32 | | |

## Benchmarks (from `98` §1, filled from `93` after profiling) — checked when the student asks

| Metric | Baseline | Latest check (date + value) | What better looks like |
|---|---|---|---|
| Lessons done | — | | 36/36, L36 exam ≥ 4/5 |
| Deck retention | — | | ≥ 80 % |
| Blunders / game | — | | |
| Accuracy | — | | |
| After opponent blunder | — | | |
| Conversion from +3 | — | | |
| Practice games at 15+10 | — | | all |
| Euwe core games | 0 | | 12 |

## Progress notes (no schedule — a line whenever something worth keeping happens)

- (nothing yet)

## Session log

- (date) — lesson N — verdict, one line on what went wrong.
