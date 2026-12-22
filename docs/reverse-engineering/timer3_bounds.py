"""Feasible constant period from the published same-generation event brackets."""
from csv import DictReader
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def bounds(rows):
    # t(c) = offset + period * c. Each interval constrains the same offset.
    # Every lower limit must be <= every upper limit. Check both directions.
    lo, hi = [], []
    for (i, a, b), (j, u, v) in combinations(rows, 2):
        lo.append((Fraction(u - b, j - i), i, j))
        hi.append((Fraction(v - a, j - i), i, j))
    return max(lo), min(hi)


def main():
    with Path(__file__).with_name("timer3-brackets.csv").open(newline="") as f:
        data = list(DictReader(f))
    if len(data) != 174:
        raise ValueError("unexpected row count")
    limits = []
    for run, expected in (("rescue", 124), ("late", 50)):
        rows = [(int(r["count"]), int(r["lower_ns"]), int(r["upper_ns"]))
                for r in data if r["run"] == run]
        if (len(rows) != expected or any(not 0 <= a < b for _, a, b in rows)
                or any(i[0] >= j[0] for i, j in zip(rows, rows[1:]))):
            raise ValueError("invalid brackets")
        low, high = bounds(rows)
        if low[0] > high[0]:
            raise ValueError("no constant period fits")
        limits.append((low[0], high[0]))
        print(run, len(rows), "brackets")
        for label, (period, i, j) in zip(("min", "max"), (low, high)):
            print(f"  {label} {float(period / 10**6):.9f} ms at {i} and {j}")
    a, b = max(lo for lo, _ in limits), min(hi for _, hi in limits)
    if a > b:
        raise ValueError("no common period fits")
    print("Common period, signed difference from 60000 ms after 120 spacings")
    for period in (a, b):
        print(f"{float(period * 120 / 10**6 - 60000):+.6f} ms")


if __name__ == "__main__":
    main()
