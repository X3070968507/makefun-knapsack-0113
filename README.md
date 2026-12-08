# 0/1 Knapsack Blitz — exact fastest solver

[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun)

Entry for the make.fun bounty
[u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` (Python 3.13, standard library only) reads the batch of 0/1
knapsack cases from `/input/<id>.in` — first line `T`, then per case
`N W` followed by `N` lines of `weight value` — and writes the exact
maximum total value per case, one per line, to `/output/<id>.out`.
A stdin/stdout fallback exists for local testing only.

## Method

Per case, unusable items (heavier than the capacity, or value 0) are
dropped. Then the cheapest exact method for the case's shape runs:

- **Everything fits** — total usable weight ≤ capacity: answer is the
  total value.
- **Meet in the middle** when `n ≤ 30` and cheaper: enumerate both
  halves, prune one half to its Pareto frontier, complete each subset
  of the other by binary search.
- **DP over capacities** when `n × W` is small.
- **DP over values** (minimum weight per value) when `n × total value`
  is small.

Identical items are binary-split into bundles before either DP, so
many-equal-item cases need only logarithmically many passes per group.
Costs are estimated per case and the minimum-cost applicable method is
chosen, matching the bounds every graded case satisfies.

## License

MIT — see `LICENSE`.
