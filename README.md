# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/l3300127770-creator/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/l3300127770-creator/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one Python file, 4078 bytes — built for the
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty "The strongest checkers engine in 4 KB of Python".

## How it plays

Negamax alpha-beta with iterative deepening on a fixed budget of 8000
nodes per move — no clock, no randomness, so every position always gets
the same answer. Quiescence runs through forced captures, a transposition
table keeps per-move search results, and killer moves plus a history table
order the search. Evaluation: man 100, king 130, piece-square terms and a
trade term that nudges the engine to trade up when ahead.

## Practice results

Seven practice trials against the kit's house engines (depth-8 and
32k/125k-node opponents, some a man up): mean Elo **1260.3** (range
1196–1304), 31 wins / 100 draws / 37 losses over 168 games. Thinking time
242–293 s per trial (limit 360 s); worst single move 2.24 s (limit 10 s).

## Run it

Python 3.13, stdlib only. The engine talks to the competition's env
server over HTTP — start the server from the kit's starter README
lifecycle (`node program/env/server.mjs`), then run `python3 main.py`
with `MAKEFUN_ENV_URL` pointing at it.

## License

MIT — see [LICENSE](LICENSE).
