[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alaminishak280-svg/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alaminishak280-svg/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A 4 KB Python checkers engine for the [make.fun Tiny Checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, 10 places, 1st $60).

- Own move generator on the 32-square board (English draughts: compulsory captures, multi-jump must continue, crowning ends the move)
- Negamax alpha-beta + transposition table (best-move ordering) + capture-only quiescence
- Killer moves + history table for move ordering (the cutting move per ply tried first)
- Iterative deepening depths 2/4/6/8 with a fixed node cap (deterministic — no clock-sized search, so final trials replay byte-for-byte)
- Transposition table, killer moves and history cleared at the start of every game, so live and replay runs agree
- Eval: man 100 + 8×rank-progress + 12 back-rank guard, king 300 + piece-square terms (central kings up to +12), +4 tempo for the side to move
- Python 3.13 stdlib only, no network, no model calls

Practice grade (local, trials 0–1): Elo ~904 (trials 961 / 846), deterministic — 2 finished, 0 nondeterministic. v6 adds king piece-square terms (central kings up to +12) + tempo (+4 for the side to move), +61 Elo over v5's ~842. A ×5 king scale was also graded (v6b, mean ~865) and rejected — it overshoots.
