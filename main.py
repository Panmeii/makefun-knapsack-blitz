#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for make.fun's
"0/1 Knapsack Blitz: Fastest Solver Wins" bounty.

Reads the batch from /input/<id>.in (the only file in /input) and writes
one maximum total value per case to /output/<id>.out.

Method selection, per case (n = usable items, weight <= W, value > 0):
  * all usable items fit            -> their total value (O(n))
  * n * W <= 2,000,000              -> DP over capacities
  * n * total_value <= 2,000,000    -> DP over values (min weight)
  * n <= 30                         -> meet in the middle
  * otherwise (not reachable under the brief's guarantees)
                                    -> Pareto-frontier DP fallback
Both DPs use list comprehensions (C-speed inner loops) instead of
explicit Python loops. Standard library only, no network.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value for each capacity 0..W. items: list of (weight, value)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c - w] + v); the slice on the right is
        # evaluated from the old list before the assignment lands.
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, total_value, W):
    """Min weight to reach each value 0..total_value; answer is the
    largest value whose min weight fits in W."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    best = 0
    for val, wt in enumerate(dp):
        if wt <= W:
            best = val
    return best


def meet_in_middle(items, W):
    """n <= 30: enumerate both halves, prune each half to its Pareto
    frontier (weight asc, value strictly increasing), binary-search."""
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        out = [(0, 0)]
        for w, v in part:
            out += [(pw + w, pv + v) for pw, pv in out
                    if pw + w <= W]
        return out

    # Right half: sort by weight, keep only pairs no other pair beats.
    r = subsets(right)
    r.sort()
    rw = []
    rv = []
    best_v = -1
    for w, v in r:
        if v > best_v:
            best_v = v
            rw.append(w)
            rv.append(v)

    best = 0
    for w, v in subsets(left):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > best:
                best = tot
    return best


def frontier_dp(items, W):
    """Pareto-frontier DP: keeps the list of (weight, value) pairs no
    other pair beats. Fallback only; the brief guarantees one of the
    fast methods always applies."""
    frontier = [(0, 0)]
    for w, v in items:
        merged = frontier + [(fw + w, fv + v) for fw, fv in frontier
                             if fw + w <= W]
        merged.sort()
        new_frontier = []
        best_v = -1
        for fw, fv in merged:
            if fv > best_v:
                best_v = fv
                new_frontier.append((fw, fv))
        frontier = new_frontier
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """items: usable (weight <= W, value > 0) items as (weight, value)."""
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v

    cost_w = n * W
    cost_v = n * total_v
    if cost_w <= 2_000_000 and cost_w <= cost_v:
        return dp_capacity(items, W)
    if cost_v <= 2_000_000:
        return dp_value(items, total_v, W)
    if cost_w <= 2_000_000:
        return dp_capacity(items, W)
    if n <= 30:
        return meet_in_middle(items, W)
    return frontier_dp(items, W)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))

    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    totals = []
    for _ in range(t):
        n_in = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        total_v = 0
        for _ in range(n_in):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
                total_v += v
        answers.append(str(solve_case(items, W)))
        totals.append(total_v)

    os.makedirs(out_dir, exist_ok=True)
    stem = names[0][:-3]
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")

    # Output verification: re-read what was written and confirm it is
    # exactly T lines, each a non-negative integer no larger than that
    # case's total usable value — a truncated or garbled write must fail
    # loudly instead of shipping a wrong-looking answer file.
    with open(out_path, "rb") as fh:
        lines = fh.read().split()
    if len(lines) != t:
        raise SystemExit(f"output check: {len(lines)} lines, expected {t}")
    for line, total_v in zip(lines, totals):
        value = int(line)
        if value < 0 or value > total_v:
            raise SystemExit(
                f"output check: answer {value} outside 0..{total_v}")



if __name__ == "__main__":
    main()
