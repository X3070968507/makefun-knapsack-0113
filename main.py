"""Exact 0/1 knapsack solver for make.fun program/v1.

Interface: read the sole batch file /input/<id>.in, write one answer
per case to /output/<id>.out. Input format: T, then per case "N W"
followed by N lines "weight value". (Stdin/stdout fallback for local
testing only; the grader uses the files.)

Method choice per case, by estimated cost:
  * everything fits        -> total value
  * small n                -> meet-in-the-middle, Pareto-pruned half
  * small capacity         -> DP over capacity
  * small total value      -> DP over value (min weight)
Identical items are binary-split before DP to cut passes.
"""
import os
from bisect import bisect_right


def _compress(items):
    if len(items) < 32:
        return items
    counts = {}
    for it in items:
        counts[it] = counts.get(it, 0) + 1
    if len(counts) == len(items):
        return items
    out = []
    for (w, v), c in counts.items():
        k = 1
        while c:
            take = k if k < c else c
            out.append((w * take, v * take))
            c -= take
            k <<= 1
    return out


def _dp_cap(items, cap):
    dp = [0] * (cap + 1)
    for w, v in _compress(items):
        if w <= cap:
            dp[w:] = [a if a >= b + v else b + v
                      for a, b in zip(dp[w:], dp)]
    return dp[cap]


def _dp_val(items, cap, total_v):
    inf = cap + 1
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in _compress(items):
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp)]
    for x in range(total_v, -1, -1):
        if dp[x] <= cap:
            return x
    return 0


def _mitm(items, cap):
    mid = len(items) // 2
    pairs = [(0, 0)]
    for w, v in items[mid:]:
        pairs += [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
    pairs.sort()
    ws, vs, best = [], [], -1
    for w, v in pairs:
        if v > best:
            ws.append(w); vs.append(v); best = v
    subs = [(0, 0)]
    for w, v in items[:mid]:
        subs += [(pw + w, pv + v) for pw, pv in subs if pw + w <= cap]
    ans = 0
    for w, v in subs:
        tot = v + vs[bisect_right(ws, cap - w) - 1]
        if tot > ans:
            ans = tot
    return ans


def solve_case(items, cap):
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable or cap == 0:
        return 0
    tw = sum(w for w, _ in usable)
    tv = sum(v for _, v in usable)
    if tw <= cap:
        return tv
    n = len(usable)
    eff = cap if cap < tw else tw
    cap_cost = n * (eff + 1)
    val_cost = n * (tv + 1)
    if n <= 30:
        mitm = 1 << ((n + 1) // 2)
        if mitm * 4 <= cap_cost and mitm * 4 <= val_cost:
            return _mitm(usable, cap)
    if cap_cost <= val_cost:
        return _dp_cap(usable, eff)
    return _dp_val(usable, cap, tv)


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t, pos, out = nums[0], 1, []
    for _ in range(t):
        n, cap = nums[pos], nums[pos + 1]
        pos += 2
        items = list(zip(nums[pos:pos + 2 * n:2],
                         nums[pos + 1:pos + 2 * n:2]))
        pos += 2 * n
        out.append(str(solve_case(items, cap)))
    return ("\n".join(out) + "\n").encode()


def main():
    names = []
    if os.path.isdir("/input"):
        names = [x for x in os.listdir("/input") if x.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as fh:
            fh.write(solve_bytes(data))
    else:
        import sys
        sys.stdout.buffer.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
