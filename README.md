# Engineering Pressure Tester

**A one-person design review board: steelmans a proposal, then attacks it from engineering, safety, cost, code, user and commercial angles and returns a severity-ranked findings log with fixes and kill criteria.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Design review). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

A review aid, not a sign-off: codes and regulations are dated pointers — confirm current editions with the approving authority.

## What's inside

```
engineering-pressure-tester/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/biases.md` | Bias probes |
| `references/case-studies.md` | Teaching cases — which lens would have caught it |
| `references/lens-bank.md` | Lens bank |
| `references/lens-routing.md` | Lens routing — default sets by proposal type |
| `references/methods.md` | Review methods — what each catches and what to borrow |
| `references/personas.md` | Stakeholder personas |
| `references/severity-evidence.md` | Severity, likelihood, priority and evidence |
| `references/sources.md` | Sources |
| `references/templates.md` | Templates |
| `references/uae-pointers.md` | UAE pointers (checked December 2026 — verify editions with the authority before relying on them) |

| Script | What it does |
|---|---|
| `scripts/ap_scorer.py` | Severity-first priority for review findings (never multiplies severity away). |
| `scripts/findings_lint.py` | Lint a findings log: location, evidence grade, fix, verify-by, generic wording, Note cap. |
| `scripts/mc_range.py` | Monte Carlo range for cost or duration: P10 / P50 / P90 and chance of exceeding a target. |
| `scripts/pugh_matrix.py` | Pugh or weighted-scoring concept matrix with a weight-sensitivity check. |
| `scripts/req_coverage.py` | Requirements coverage: flags missing design trace, missing verification and vague wording. |
| `scripts/tornado.py` | Tornado sensitivity: which assumption swings the outcome most. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/engineering-pressure-tester ~/.claude/skills/engineering-pressure-tester
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/engineering-pressure-tester .claude/skills/engineering-pressure-tester
```

**Claude.ai / Claude desktop app**: download [`dist/engineering-pressure-tester.skill`](dist/engineering-pressure-tester.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Red-team this chiller plant method statement before we submit the tender.

> Poke holes in my product design — engineering and selling side.

> Will investors buy this pitch? Be brutal.

> Stress-test this AI agent architecture for failure modes.

> What's wrong with this game concept before I build it?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
