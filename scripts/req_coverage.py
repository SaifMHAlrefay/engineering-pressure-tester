#!/usr/bin/env python3
"""Requirements coverage: flags missing design trace, missing verification and vague wording.

Input CSV/JSON columns: id, text, design_ref, verification (test / analysis / inspection /
demonstration), owner (optional).

    python req_coverage.py requirements.csv
    python req_coverage.py --selftest
"""
import argparse
import re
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

VAGUE = ["robust", "fast", "user-friendly", "user friendly", "easy", "approximately", "about",
         "as needed", "adequate", "sufficient", "optimal", "state-of-the-art", "flexible",
         "minimal", "maximise", "maximize", "minimise", "minimize", "high quality", "etc",
         "tbd", "tbc", "and/or", "where possible", "if practical", "best"]
METHODS = {"test", "analysis", "inspection", "demonstration"}


def check(rows):
    issues = []
    for r in rows:
        rid, text = r.get("id", "?"), str(r.get("text", ""))
        low = text.lower()
        hits = [v for v in VAGUE if re.search(r"(?<![a-z])" + re.escape(v) + r"(?![a-z])", low)]
        if hits:
            issues.append((rid, "vague", ", ".join(hits)))
        if not re.search(r"\d", text):
            issues.append((rid, "no number", "no measurable value or limit"))
        if not str(r.get("design_ref", "")).strip():
            issues.append((rid, "untraced", "no design element satisfies it"))
        ver = str(r.get("verification", "")).strip().lower()
        if not ver:
            issues.append((rid, "unverified", "no verification method"))
        elif not any(m in ver for m in METHODS):
            issues.append((rid, "unverified", f"'{ver}' is not test/analysis/inspection/demonstration"))
    return issues


def selftest():
    rows = [
        {"id": "R1", "text": "Supply 18 C chilled water at 450 kW peak load", "design_ref": "CH-01",
         "verification": "Test at commissioning"},
        {"id": "R2", "text": "System shall be robust and user-friendly", "design_ref": "",
         "verification": ""},
        {"id": "R3", "text": "Noise below 35 dB(A) in bedrooms", "design_ref": "AHU-2",
         "verification": "guess"},
    ]
    iss = check(rows)
    kinds = {(i, k) for i, k, _ in iss}
    assert not any(i == "R1" for i, _, _ in iss), iss
    assert {("R2", "vague"), ("R2", "untraced"), ("R2", "unverified"), ("R2", "no number")} <= kinds
    assert ("R3", "unverified") in kinds
    print(f"selftest ok: R1 clean; R2 flagged vague/untraced/unverified/no number; R3 bad method "
          f"({len(iss)} issues)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give a requirements file or --selftest")
    rows = load_rows(a.file)
    iss = check(rows)
    for rid, kind, msg in iss:
        print(f"{rid:<8}{kind:<12}{msg}")
    clean = len({r.get('id') for r in rows} - {i for i, _, _ in iss})
    print(f"\n{clean}/{len(rows)} requirements clean; {len(iss)} issues")


if __name__ == "__main__":
    sys.exit(main())
