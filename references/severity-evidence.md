# Severity, likelihood, priority and evidence

## Severity (what happens if the finding is real)

| Grade | Meaning | Rule |
|---|---|---|
| S4 Showstopper | Credible serious injury or death; legal or code non-compliance; loss of core function; value proposition fails | Resolve, or have the decision maker explicitly accept it, before proceeding. Likelihood never downgrades it. |
| S3 Major | Significant cost, schedule or performance hit; likely rejection by a key stakeholder | Fix before the next gate |
| S2 Minor | Local inefficiency or weakness | Log; fix when convenient |
| S1 Note | Preference or improvement idea | ≤3 per report; never lead with them |

## Likelihood

L1 Remote · L2 Possible · L3 Likely · L4 Near-certain (or already happening).

## Priority (severity-first lookup — never multiply)

| | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| **S4** | ACT NOW | ACT NOW | ACT NOW | ACT NOW |
| **S3** | REVIEW | ACT NOW | ACT NOW | ACT NOW |
| **S2** | LOG | LOG | REVIEW | REVIEW |
| **S1** | LOG | LOG | LOG | LOG |

This is a simple severity-first rule set in the spirit of FMEA "action priority": a severe issue can
never hide behind a low probability, which is the weakness of multiplied risk-priority numbers.
Detection, if known, can only raise priority (an undetectable S3 → ACT NOW), never lower it.
`scripts/ap_scorer.py` applies this table.

## Fix hierarchy

1. Eliminate the hazard or flaw by design.
2. Prevent the cause (process, interlock, spec, supplier control).
3. Detect it early (test, inspection, monitoring, alarm).
4. Mitigate the consequence (protection, redundancy, contingency, insurance).
5. Inform (warnings, training) — weakest; never the only control for S4.

## Evidence grades

| Grade | Meaning | How to write it |
|---|---|---|
| Verified | Points to a calculation, code clause, test, quote, document or data | State it as a finding with the reference |
| Inferred | Follows logically from facts in the proposal | State it with the reasoning chain |
| Speculative | Plausible but unsupported | Write as a question + "verify by"; an S4 Speculative becomes an **urgent question**, not a verdict |

## Risk framing

Treat risk as the effect of uncertainty on objectives (ISO 31000): every finding names the objective
it threatens (safety, compliance, cost, schedule, performance, sales, reputation).

## Phrasing

Pattern: **Observation → Risk to → Why (evidence) → Fix → Verify by.**

| Avoid | Prefer |
|---|---|
| "You forgot the dampers." | "The deck has no lateral damping; crowd loading could excite sway (risk: closure). Add a crowd test and damping allowance." |
| "This won't sell." | "No evidence yet that owners will pay AED 3,000; three paid pilots would settle it." |
| "Bad idea." | "The idea works if X holds; X is untested — here is the cheapest test." |
| Ten minor nits first | Showstoppers first, then Majors; Notes last and capped |

Lead with the steelman and what is genuinely strong. Pair every Showstopper with a path forward.

## Anti-generic test

Delete the proposal's name from the finding. If it is still true of any proposal, it is generic:
sharpen it with a location, number or mechanism, or cut it.
