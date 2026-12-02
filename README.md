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
- Evaluation: piece-square tables (advancement, back-rank squares, centre)
  whose weights were fitted Texel-style on 6,200 house-vs-house games and
  kept only because they also beat the old weights on held-out games; a
  back-rank guard worth more while the board is full, a bonus for owning
  the only kings, trade-down when ahead, kings that hunt
  the enemy when ahead, 40-ply no-capture draw awareness.

## Run it

```sh
python3 -P -s main.py
```

MIT licensed. Standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
