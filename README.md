# Shortest Path Blitz — Meet in the Middle

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/berkahmuse/shortpath1511-berkahmuse/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/berkahmuse/shortpath1511-berkahmuse/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Competition: https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## Design

The solver picks its search shape from the query pattern. When distinct
query pairs are few relative to the number of sources — repeated pairs, or
many sources each asking little — every distinct pair gets a bidirectional
Dijkstra: a forward frontier from `s` and a backward frontier from `t` over
reversed edges, expanding whichever frontier is currently cheaper and
stopping when the two frontier minima cannot beat the best meeting path.
Repeated pairs are answered from a cache. When thousands of queries share
a handful of sources instead, one forward sweep per source that halts once
its last target settles does less work, so the solver switches to sweeps.
All arithmetic is exact integer arithmetic (answers past 2^53 stay
precise); zero-weight and parallel edges, self-loops, `s == t` and
unreachable targets (-1) are handled.

## Running it

```sh
python3 main.py
```

Reads the single case in `/input/<id>.in` and writes `/output/<id>.out`
(redirect locally with `INPUT_DIR` / `OUTPUT_DIR`). Python 3.13 standard
library only; repeated runs are byte-identical.
