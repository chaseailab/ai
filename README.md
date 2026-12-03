[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chaseailab/ai/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chaseailab/ai/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201/badge)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers

The strongest checkers engine in 4 KB of Python. Plays 8x8 English draughts
(OpenSpiel dialect: compulsory capture, multi-jump with the same piece,
crowning ends the move, no flying kings) against the make.fun house ladder.

How it works: bitboard move generator (precomputed step/jump tables),
alpha-beta with iterative deepening to a fixed 6,000-node budget
(deterministic — no clock, no unseeded randomness), transposition table,
killer + history move ordering, quiescence through forced captures, and an
evaluation of material (man 100 / king 300), piece-square terms, and a
trade bonus when ahead.

## Run it

```sh
python3 main.py
```

The engine talks to the make.fun env at `MAKEFUN_ENV_URL` (`/game`, `/move`,
`/resign`) until the trial reports done. Standard library only, Python 3.13.
