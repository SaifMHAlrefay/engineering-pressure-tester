#!/usr/bin/env python3
"""Lint a findings log: location, evidence grade, fix, verify-by, generic wording, Note cap.

    python findings_lint.py findings.csv      (exit code 1 if errors)
    python findings_lint.py --selftest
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

REQUIRED = ["location", "observation", "severity", "evidence_grade", "fix", "verify_by"]
GRADES = {"verified", "inferred", "speculative"}
GENERIC = [r"\bneeds? more detail\b", r"\bcould be (better|improved)\b", r"\bconsider improving\b",
           r"\bmay be an issue\b", r"\bnot (very )?clear\b$", r"\bbe careful\b", r"\bthink about\b",
           r"\bgenerally\b", r"\boverall (it|this) (is|looks)\b"]


def sev_num(v):
    s = str(v).strip().upper().lstrip("S")
    return int(float(s)) if s else 0


def lint(rows, max_main=10, max_notes=3):
    errors, warnings = [], []
    notes = 0
    for i, r in enumerate(rows, 1):
        fid = r.get("id") or f"F{i}"
        for f in REQUIRED:
            if not str(r.get(f, "")).strip():
                errors.append(f"{fid}: missing {f}")
        grade = str(r.get("evidence_grade", "")).strip().lower()
        if grade and grade not in GRADES:
            errors.append(f"{fid}: evidence_grade must be Verified / Inferred / Speculative")
        obs = str(r.get("observation", "")).strip()
        if grade == "speculative" and not obs.endswith("?") and "question" not in obs.lower():
            errors.append(f"{fid}: speculative finding must be phrased as a question")
        if grade == "verified" and not str(r.get("evidence", "")).strip():
            warnings.append(f"{fid}: 'Verified' but no evidence reference given")
        for pat in GENERIC:
            if re.search(pat, obs, re.I):
                warnings.append(f"{fid}: generic wording ('{re.search(pat, obs, re.I).group(0)}') — "
                                "add a location, number or mechanism")
                break
        if len(obs.split()) < 6 and obs:
            warnings.append(f"{fid}: observation is very short — is it specific?")
        try:
            if sev_num(r.get("severity", 0)) == 1:
                notes += 1
        except ValueError:
            errors.append(f"{fid}: unreadable severity")
    if notes > max_notes:
        errors.append(f"{notes} Notes (S1) — cap is {max_notes}; move the rest to the appendix")
    main = [r for r in rows if str(r.get("appendix", "")).strip().lower() not in ("yes", "true", "1")]
    if len(main) > max_main:
        warnings.append(f"{len(main)} findings in main report — cap is {max_main}; push the rest "
                        "to the appendix (appendix=yes)")
    return errors, warnings


def selftest():
    good = {"id": "F1", "location": "Sec 4.2 hanger rod", "observation":
            "Two-rod substitution doubles the load on the box-beam connection",
            "severity": "S4", "evidence_grade": "Inferred", "fix": "Redesign connection",
            "verify_by": "Capacity check under factored load"}
    bad = {"id": "F2", "location": "", "observation": "Needs more detail", "severity": "S2",
           "evidence_grade": "Speculative", "fix": "", "verify_by": ""}
    notes = [{**good, "id": f"N{i}", "severity": "S1"} for i in range(4)]
    e, w = lint([good])
    assert not e, e
    e, w = lint([bad])
    assert any("missing location" in x for x in e) and any("question" in x for x in e)
    assert any("generic" in x for x in w)
    e, _ = lint([good] + notes)
    assert any("cap is 3" in x for x in e)
    print("selftest ok: clean finding passes; missing fields, unquestioned speculation, generic "
          "wording and >3 Notes are caught")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--max-main", type=int, default=10)
    ap.add_argument("--max-notes", type=int, default=3)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give a findings file or --selftest")
    errors, warnings = lint(load_rows(a.file), a.max_main, a.max_notes)
    for x in errors:
        print("ERROR  ", x)
    for x in warnings:
        print("WARNING", x)
    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
