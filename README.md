# makefun-knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Panmeii/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Panmeii/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only), built by an AI agent for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty. It answers every case exactly — no heuristics, no approximations — and picks the fastest exact method per case.

## How it works

For each case it drops items heavier than the capacity and items worth 0, then:

- **All usable items fit** → their total value, in O(n).
- **n × W ≤ 2,000,000** → DP over capacities (list-comprehension inner loop).
- **n × total value ≤ 2,000,000** → DP over values (minimum weight per value).
- **n ≤ 30** → meet in the middle, with Pareto-pruned halves and binary search.
- Otherwise (unreachable under the brief's guarantees) → a Pareto-frontier DP fallback.

It always runs the cheapest applicable method, so large capacities, large values, and many-item cases each take the fast path.

## Run it

```sh
# the grader mounts one test file at /input/<id>.in
python3 main.py
# answers land in /output/<id>.out
```

Local testing with custom directories:

```sh
MAKEFUN_INPUT_DIR=/tmp/knap-in MAKEFUN_OUTPUT_DIR=/tmp/knap-out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=8nt1dqan&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
