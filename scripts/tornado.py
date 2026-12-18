#!/usr/bin/env python3
"""Tornado sensitivity: which assumption swings the outcome most.

JSON input:
  {"formula": "units * price - fixed - units * unit_cost",
   "vars": {"units": [400, 600, 800], "price": [2500, 3000, 3200], ...}}   # [low, base, high]
The formula may use + - * / ** ( ), numbers, variable names, min(), max(), abs(), round().

    python tornado.py model.json
    python tornado.py --selftest
"""
import argparse
import ast
import json
import operator
import sys

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}
FUNCS = {"min": min, "max": max, "abs": abs, "round": round}


def evaluate(expr, env):
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.Name):
            if n.id not in env:
                raise ValueError(f"unknown variable '{n.id}'")
            return env[n.id]
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS:
            return FUNCS[n.func.id](*[ev(a) for a in n.args])
        raise ValueError(f"unsupported expression element: {ast.dump(n)[:40]}")
    return ev(ast.parse(expr, mode="eval"))


def tornado(formula, vars_):
    base_env = {k: v[1] for k, v in vars_.items()}
    base = evaluate(formula, base_env)
    rows = []
    for k, (lo, _, hi) in vars_.items():
        a = evaluate(formula, {**base_env, k: lo})
        b = evaluate(formula, {**base_env, k: hi})
        rows.append((k, a, b, abs(b - a)))
    rows.sort(key=lambda r: -r[3])
    return base, rows


def render(base, rows, width=30):
    top = rows[0][3] or 1
    lines = [f"Base outcome: {base:,.2f}", f"{'Variable':<16}{'at low':>14}{'at high':>14}  swing"]
    for k, a, b, s in rows:
        bar = "#" * max(1, round(width * s / top))
        lines.append(f"{k:<16}{a:>14,.2f}{b:>14,.2f}  {bar} {s:,.2f}")
    lines.append(f"\nMost load-bearing assumption: {rows[0][0]} — test it first.")
    return "\n".join(lines)


def selftest():
    model = {"formula": "units * (price - unit_cost) - fixed",
             "vars": {"units": [400, 600, 800], "price": [2500, 3000, 3200],
                      "unit_cost": [1800, 2000, 2400], "fixed": [200000, 250000, 300000]}}
    base, rows = tornado(model["formula"], model["vars"])
    assert base == 350000, base                     # 600*1000 - 250000
    assert rows[0][0] == "price", rows              # price swing 600*700 = 420000
    assert abs(rows[0][3] - 420000) < 1e-6
    try:
        evaluate("__import__('os')", {})
        raise AssertionError("unsafe call allowed")
    except ValueError:
        pass
    print("selftest ok: base 350,000; price is the biggest swing (420,000); unsafe input rejected")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.file:
        ap.error("give a model .json or --selftest")
    with open(a.file, encoding="utf-8") as fh:
        m = json.load(fh)
    print(render(*tornado(m["formula"], m["vars"])))


if __name__ == "__main__":
    sys.exit(main())
