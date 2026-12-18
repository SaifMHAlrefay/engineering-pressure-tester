#!/usr/bin/env python3
"""Pugh or weighted-scoring concept matrix with a weight-sensitivity check.

JSON input:
  {"mode": "weighted" | "pugh",
   "criteria": [{"name": "Cost", "weight": 3}, ...],
   "concepts": {"Datum": [0, 0, ...], "Option B": [1, -1, ...]}}
Pugh scores are +1 / 0 / -1 versus the datum; weighted scores are 1-5.

    python pugh_matrix.py matrix.json
    python pugh_matrix.py --selftest
"""
import argparse
import json
import sys


def totals(criteria, concepts, weights=None):
    w = weights or [c["weight"] for c in criteria]
    wsum = sum(w) or 1
    return {name: sum(s * wi for s, wi in zip(scores, w)) / wsum for name, scores in concepts.items()}


def ranking(criteria, concepts, weights=None):
    t = totals(criteria, concepts, weights)
    return sorted(t.items(), key=lambda kv: -kv[1])


def sensitivity(criteria, concepts, swing=0.2):
    base_winner = ranking(criteria, concepts)[0][0]
    flips = []
    w0 = [c["weight"] for c in criteria]
    for i, c in enumerate(criteria):
        for f in (1 - swing, 1 + swing):
            w = list(w0)
            w[i] = w0[i] * f
            win = ranking(criteria, concepts, w)[0][0]
            if win != base_winner:
                flips.append(f"{c['name']} weight x{f:.1f} -> {win} wins")
    return base_winner, flips


def run(data, swing=0.2):
    crit, conc = data["criteria"], data["concepts"]
    for name, scores in conc.items():
        if len(scores) != len(crit):
            raise ValueError(f"{name}: {len(scores)} scores for {len(crit)} criteria")
    lines = ["Rank  Concept               Weighted score"]
    for i, (n, s) in enumerate(ranking(crit, conc), 1):
        lines.append(f"{i:<6}{n:<22}{s:+.2f}")
    win, flips = sensitivity(crit, conc, swing)
    if flips:
        lines.append(f"\nFRAGILE: the winner changes with a ±{swing:.0%} weight change:")
        lines += ["  " + f for f in flips]
    else:
        lines.append(f"\nRobust: {win} still wins with any single weight ±{swing:.0%}.")
    return "\n".join(lines), win, flips


def selftest():
    data = {"mode": "weighted",
            "criteria": [{"name": "Cost", "weight": 3}, {"name": "Safety", "weight": 5},
                         {"name": "Speed", "weight": 2}],
            "concepts": {"A": [5, 3, 4], "B": [3, 5, 3], "C": [2, 2, 5]}}
    out, win, flips = run(data)
    assert win == "B", out          # B: (9+25+6)/10 = 4.0 vs A: (15+15+8)/10 = 3.8
    close = {"criteria": [{"name": "x", "weight": 1}, {"name": "y", "weight": 1}],
             "concepts": {"P": [1, 0], "Q": [0, 1.05]}}
    _, win2, flips2 = run(close)
    assert win2 == "Q" and flips2, "near-tie should be flagged fragile"
    print("selftest ok: B wins 4.00 vs A 3.80; near-ties flagged as fragile")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--swing", type=float, default=0.2)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give a matrix .json or --selftest")
    with open(a.file, encoding="utf-8") as fh:
        print(run(json.load(fh), a.swing)[0])


if __name__ == "__main__":
    sys.exit(main())
