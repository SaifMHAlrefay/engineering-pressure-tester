#!/usr/bin/env python3
"""Severity-first priority for review findings (never multiplies severity away).

Input: CSV or JSON findings with `severity` (S1-S4, 1-4, or 1-10 FMEA-style), `likelihood`
(L1-L4, 1-4, or 1-10) and optional `detection` (easy / hard / none). Prints a sorted log.

    python ap_scorer.py findings.csv
    python ap_scorer.py --selftest
"""
import argparse
import sys

import csv
import json
from pathlib import Path


def load_rows(path):
    """Load a list of dicts from .csv or .json (a list, or {"findings": [...]})."""
    p = Path(path)
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix.lower() == ".json":
        data = json.loads(text)
        if isinstance(data, dict):
            for key in ("findings", "requirements", "items", "rows"):
                if key in data:
                    return data[key]
        return data
    return list(csv.DictReader(text.splitlines()))

TABLE = {  # severity -> priority by likelihood 1..4
    4: ["ACT NOW", "ACT NOW", "ACT NOW", "ACT NOW"],
    3: ["REVIEW", "ACT NOW", "ACT NOW", "ACT NOW"],
    2: ["LOG", "LOG", "REVIEW", "REVIEW"],
    1: ["LOG", "LOG", "LOG", "LOG"],
}
RANK = {"ACT NOW": 0, "REVIEW": 1, "LOG": 2}
NAMES = {4: "Showstopper", 3: "Major", 2: "Minor", 1: "Note"}


def to_scale4(value, field):
    """Accept S3 / L2 / 3 / 9 (1-10) and return 1-4."""
    s = str(value).strip().upper().lstrip("SL")
    if not s:
        raise ValueError(f"missing {field}")
    n = int(float(s))
    if 1 <= n <= 4:
        return n
    if 5 <= n <= 10:  # 1-10 scale
        return 4 if n >= 9 else 3 if n >= 7 else 2
    raise ValueError(f"{field} out of range: {value}")


def priority(sev, lik, detection=""):
    p = TABLE[sev][lik - 1]
    det = str(detection or "").strip().lower()
    if det in ("hard", "none") and sev >= 3:
        p = "ACT NOW"          # undetectable serious issue: never wait
    elif det in ("hard", "none") and p == "LOG" and sev == 2:
        p = "REVIEW"
    return p


def score(rows):
    out = []
    for i, r in enumerate(rows, 1):
        sev = to_scale4(r.get("severity", ""), "severity")
        lik = to_scale4(r.get("likelihood", "") or 2, "likelihood")
        p = priority(sev, lik, r.get("detection", ""))
        out.append({**r, "S": sev, "L": lik, "priority": p,
                    "id": r.get("id") or f"F{i}"})
    out.sort(key=lambda x: (RANK[x["priority"]], -x["S"], -x["L"]))
    return out


def report(scored):
    lines = [f"{'ID':<6}{'Priority':<10}{'Sev':<16}{'L':<4}Observation"]
    for r in scored:
        obs = (r.get("observation") or r.get("finding") or "")[:70]
        lines.append(f"{r['id']:<6}{r['priority']:<10}{'S%d %s' % (r['S'], NAMES[r['S']]):<16}"
                     f"L{r['L']:<3}{obs}")
    counts = {k: sum(1 for r in scored if r["priority"] == k) for k in RANK}
    lines.append(f"\nACT NOW: {counts['ACT NOW']}  REVIEW: {counts['REVIEW']}  LOG: {counts['LOG']}")
    return "\n".join(lines)


def selftest():
    rows = [
        {"id": "A", "severity": "S4", "likelihood": "L1", "observation": "rare but fatal"},
        {"id": "B", "severity": "2", "likelihood": "4", "observation": "frequent minor"},
        {"id": "C", "severity": "S3", "likelihood": "L1", "detection": "none", "observation": "hidden major"},
        {"id": "D", "severity": "9", "likelihood": "2", "observation": "FMEA 1-10 scale"},
        {"id": "E", "severity": "S1", "likelihood": "L4", "observation": "note"},
    ]
    s = {r["id"]: r for r in score(rows)}
    assert s["A"]["priority"] == "ACT NOW", "severity must not be diluted by low likelihood"
    assert s["B"]["priority"] == "REVIEW"
    assert s["C"]["priority"] == "ACT NOW", "undetectable major escalates"
    assert s["D"]["S"] == 4 and s["D"]["priority"] == "ACT NOW"
    assert s["E"]["priority"] == "LOG"
    assert [r["id"] for r in score(rows)][:3] == ["D", "A", "C"]
    print("selftest ok: S4/L1 -> ACT NOW; undetectable S3 -> ACT NOW; S1 -> LOG")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?", help="findings .csv or .json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give a findings file or --selftest")
    print(report(score(load_rows(a.file))))


if __name__ == "__main__":
    sys.exit(main())
