[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![make.fun bounty](https://make.fun/badge-bounty.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun entry](https://make.fun/badge-entry.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A 4 KB Python checkers engine for the [make.fun Tiny Checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, 10 places, 1st $60).

- Own move generator on the 32-square board (English draughts: compulsory captures, multi-jump must continue, crowning ends the move)
- Negamax alpha-beta + transposition table (best-move ordering) + capture-only quiescence
- Iterative deepening depths 2/4/6/8 with a fixed node cap (deterministic — no clock-sized search, so final trials replay byte-for-byte)
- Transposition table cleared at the start of every game, so live and replay runs agree
- Eval: man 100 + 8×rank-progress + 12 back-rank guard, king 300
- Python 3.13 stdlib only, no network, no model calls

Practice grade (local, trials 0–1): Elo ~702, deterministic — 2 finished, 0 nondeterministic.
