#!/usr/bin/env python3
"""Monte Carlo range for cost or duration: P10 / P50 / P90 and chance of exceeding a target.

Input CSV/JSON items with: name, low, likely, high (triangular, or --pert for PERT-beta).
Optional --uplift (e.g. 0.2) applies a reference-class uplift to the total.

    python mc_range.py items.csv --target 1200000 --uplift 0.15
    python mc_range.py --selftest
"""
import argparse
import random
import sys


def load_rows(path):
    import csv
    import json
    from pathlib import Path
    p = Path(path)
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix.lower() == ".json":
        d = json.loads(text)
        return d.get("items", d) if isinstance(d, dict) else d
    return list(csv.DictReader(text.splitlines()))


def pert(rng, lo, ml, hi, lam=4.0):
    if hi == lo:
        return lo
    a = 1 + lam * (ml - lo) / (hi - lo)
    b = 1 + lam * (hi - ml) / (hi - lo)
    return lo + rng.betavariate(a, b) * (hi - lo)


def simulate(items, n=10000, seed=42, use_pert=False, uplift=0.0):
    rng = random.Random(seed)
    parsed = []
    for it in items:
        lo, ml, hi = float(it["low"]), float(it["likely"]), float(it["high"])
        if not lo <= ml <= hi:
            raise ValueError(f"{it.get('name', '?')}: need low <= likely <= high")
        parsed.append((lo, ml, hi))
    totals = []
    for _ in range(n):
        t = sum(pert(rng, *p) if use_pert else rng.triangular(p[0], p[2], p[1]) for p in parsed)
        totals.append(t * (1 + uplift))
    totals.sort()
    pct = lambda q: totals[min(n - 1, int(q * n))]
    base = sum(p[1] for p in parsed)
    return {"base_sum_of_likely": base, "P10": pct(0.10), "P50": pct(0.50), "P90": pct(0.90),
            "mean": sum(totals) / n, "totals": totals}


def exceed(totals, target):
    return sum(1 for t in totals if t > target) / len(totals)


def selftest():
    items = [{"name": "a", "low": 90, "likely": 100, "high": 150},
             {"name": "b", "low": 180, "likely": 200, "high": 300},
             {"name": "c", "low": 50, "likely": 50, "high": 50}]
    r = simulate(items, n=20000, seed=1)
    assert r["base_sum_of_likely"] == 350
    assert r["P10"] < r["P50"] < r["P90"]
    assert r["P50"] > 350, "right-skewed items: P50 should exceed the sum of most-likely values"
    assert 0.5 < exceed(r["totals"], 350) < 1.0
    r2 = simulate(items, n=20000, seed=1, uplift=0.2)
    assert abs(r2["P50"] - r["P50"] * 1.2) < 1e-6
    print(f"selftest ok: sum of likely 350 -> P50 {r['P50']:.1f}, P90 {r['P90']:.1f}; "
          f"P(>350) {exceed(r['totals'], 350):.0%}; uplift scales correctly")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--target", type=float)
    ap.add_argument("--uplift", type=float, default=0.0, help="reference-class uplift, e.g. 0.2")
    ap.add_argument("--n", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--pert", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give an items file or --selftest")
    r = simulate(load_rows(a.file), a.n, a.seed, a.pert, a.uplift)
    print(f"Sum of most-likely values: {r['base_sum_of_likely']:,.0f}")
    print(f"P10 {r['P10']:,.0f}   P50 {r['P50']:,.0f}   P90 {r['P90']:,.0f}   mean {r['mean']:,.0f}")
    if a.uplift:
        print(f"(includes reference-class uplift of {a.uplift:.0%})")
    if a.target is not None:
        print(f"Chance of exceeding {a.target:,.0f}: {exceed(r['totals'], a.target):.0%}")


if __name__ == "__main__":
    sys.exit(main())
