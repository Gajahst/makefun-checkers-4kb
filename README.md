# makefun-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Gajahst/makefun-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Gajahst/makefun-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts engine (OpenSpiel rules) in one 4 KB Python file.

- 36-bit ghost-square bitboards; the side to move always moves "up", so one
  move generator serves both sides.
- Negamax alpha-beta with PVS and late-move reductions, iterative deepening
  on a fixed node budget (never a clock), so replays play the same moves.
- Forced-capture quiescence, transposition table, history ordering.
- Evaluation: a tiny network written out in the source. Material plus three
  hidden units, each a clipped sum of per-square weights for men and kings
  (mover-relative), all packed into 12-bit lanes so one table lookup per
  9-square chunk sums every unit at once. Its 384 weights were fitted on
  460k quiet positions from 6,200 house-vs-house games, each labelled with
  a blend of the game's result (20%) and a depth-8 search score (80%), and
  kept because they beat the old tables in matches and full trials.
  On top: kings that hunt the enemy when ahead, 40-ply no-capture draw
  awareness.

## Run it

```sh
python3 -P -s main.py
```

MIT licensed. Standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
