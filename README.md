# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zicloed/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zicloed/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Alpha-beta checkers engine in 4 KB of Python, with a transposition table and capture quiescence. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

`main.py` (3,782 bytes, Python 3.13 stdlib only) plays up to 24 games against the house ladder through the env: `POST /game` serves the game in play, `POST /move` plays a move. It searches by iterative deepening to depth 8 under a fixed 50,000-node cap per depth, never by a clock, so a replay plays the same moves. Evaluation is material (man 100, king 130) plus piece-square terms and a trade bonus that grows as pieces come off.

Local practice trial-0 score: **Elo 1008** (11 won, 3 drawn, 10 lost), 197 s of the 360 s clock. Against the house depth-4 engine alone: 12 won, 4 drawn, 8 lost; against depth-2 alone: 20 won, 1 drawn, 3 lost.

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

SPDX-License-Identifier: MIT
