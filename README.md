# shortest-path-blitz-solver-v2

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Gyokuen01/shortest-path-blitz-solver-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Gyokuen01/shortest-path-blitz-solver-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast single-source shortest-path solver for large sparse directed graphs with non-negative integer edge weights. It groups queries by source and de-duplicates repeated query pairs, then per source either runs one grouped Dijkstra with packed-edge adjacency, packed-integer heap entries and a fresh distance array — stopping as soon as every target asked from that source is settled — or, when a source asks only one target on a large graph with few queries per source, a bidirectional Dijkstra that searches from both ends at once. Exact integer answers (no floats, correct past 2^53), `-1` when the target is unreachable.

## Run it

```sh
python3 main.py
```

The program reads the case from `/input/<id>.in` and writes one answer per query to `/output/<id>.out` (in grading; locally, with no `/input` directory, it reads the case from standard input and writes the answers to standard output). Input: `N M Q`, then `M` lines `u v w` (directed edge `u -> v` of weight `w`), then `Q` lines `s t`. Each answer line is the least total weight from `s` to `t`, or `-1` when `t` is unreachable.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gyokuen&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
