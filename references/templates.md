# Templates

## 1. Review report

```
PRESSURE TEST — [proposal]     Type: [ ]   Stage: [ ]   Date: [ ]
Review purpose: [decision this informs, decision maker]

VERDICT: Proceed / Proceed with conditions / Rework / Stop    Confidence: H/M/L
What would change the verdict: [evidence]

STEELMAN (3–5 lines)

TOP FINDINGS (≤10, priority order)
[F1] S_ · L_ · Priority · Evidence — Where — Observation — Risk to — Fix — Verify by

KILL CRITERIA
ASSUMPTIONS REGISTER (critical ones)
LENS COVERAGE: run [..]; skipped [..] because [..]
PERSONA QUESTIONS: hardest question per stakeholder + best current answer
HANDOFFS: [skill → what to deep-dive]
APPENDIX: full findings log
```

## 2. Findings log (CSV columns — used by the scripts)

`id,lens,persona,location,observation,risk_to,severity,likelihood,detection,evidence_grade,evidence,fix,verify_by,owner,status`

- severity S1–S4 (or 1–4), likelihood L1–L4, detection optional: `easy`, `hard`, `none`.
- status: Open / Closure plan / Closed.

## 3. Kill criteria

```
If [measurable condition] by [date or gate], then [stop / pivot / descope].
Tests assumption: [A#]   Cheapest test: [ ]   Pre-committed by: [decision maker]
```
Examples:
- If fewer than 3 of 10 target clients sign a paid pilot at AED X within 6 weeks, stop.
- If the connection check exceeds 60% of capacity under factored load, redesign before detailed design.
- If the authority rejects the alternative fire-engineering solution at pre-consultation, revert to
  the prescriptive design.
- If the bot's paper-trading results after fees fall below half the backtest, do not go live.

## 4. Assumptions register

`id,assumption,category,criticality,confidence,evidence_today,test,owner,due,status`

Sort: criticality High + confidence Low first — these are the load-bearing guesses that kill
criteria should target.

## 5. Stage checklists

**Concept:** problem and user named · value in one paragraph · alternatives incl. "do nothing" ·
order-of-magnitude feasibility · key hazards · critical assumptions listed · cheapest kill test.

**Preliminary:** requirements numeric and traced · trade studies · interfaces and owners · margins ·
hazard analysis · cost and schedule basis with contingency · risk list.

**Detailed:** specs and drawings complete · analyses done · verification plan · build or install
method · operations and maintenance plan · earlier findings closed or with closure plans.

**Bid / pitch:** compliance matrix · qualifications listed · price basis · programme · method
statement · references and proof · answers to the seven objections · VE options separate.
