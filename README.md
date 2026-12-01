[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hadhi2004xx/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hadhi2004xx/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201

A checkers engine in at most 4,096 bytes of Python 3.13 stdlib, written for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: negamax alpha-beta with quiescence (captures
only), a transposition table, iterative deepening on a fixed node budget
(never a clock), and a material + piece-square evaluation. It talks to the
trial env at `MAKEFUN_ENV_URL` only and makes no model calls.

Deterministic: fixed node budget per move, no wall clock, no unseeded
randomness, so a replayed trial plays move for move the same.
