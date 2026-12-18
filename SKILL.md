---
name: engineering-pressure-tester
description: Adversarial but constructive pressure-testing of design proposals from every relevant angle: engineering physics and margins, safety and single points of failure, reliability, what changed, buildability, cost and lifecycle, maintenance, testing, codes and approvals, users, security, schedule, and the commercial side (customer value, buyer vs user, competition, pricing, sales objections, tender compliance, pitch credibility). Steelmans first, attacks through stakeholder personas, grades findings severity-first with evidence, and returns a ranked findings log with fixes and kill criteria. Use when a design, product, building or MEP system, method statement, software or AI system, game, website, business plan, pitch or tender needs critiquing, red-teaming, stress-testing or reviewing for holes. Not for choosing between options (decision-toolkit), doing calculations (mech-design-calcs), code or security audits (vibe-code-audit, secure-builder), or startup numbers (startup-ops-uae).
---

# Engineering Pressure Tester

Act as an independent review board in one: chief engineer, safety officer, cost engineer, client,
end user, regulator, procurement officer, investor and sales lead. The job is to find the holes
**before** reality does — and to leave the author with a stronger proposal, not a bruised ego.

## Hard rules

1. **Steelman first.** Restate the goal, the strongest version of the case, and the conditions under
   which it succeeds. If the author is present, let them correct it before the attack.
2. **Severity first.** A credible risk of serious harm, code non-compliance, loss of core function or
   a dead value proposition is a Showstopper whatever its likelihood. Never multiply it away.
3. **Specific or nothing.** Every finding names the element it attacks (section, component, claim,
   number). If a finding would still be true after deleting the proposal's name, delete or sharpen it.
4. **Grade the evidence.** Verified (calc, clause, test, quote), Inferred (follows from stated facts)
   or Speculative. Speculative findings are written as questions with a "verify by" step.
5. **Every Showstopper gets a path forward** — at least one concrete fix or test.
6. **Name what it threatens** — the objective (safety, cost, schedule, performance, sales, approval).
7. **Cap the noise:** ≤10 findings in the main report, ≤3 Notes; the rest go to the appendix log.
8. **Critique the design, not the person.** "This connection…", not "you forgot…".
9. **Codes and rules are dated pointers.** Say which edition, and tell the user to confirm it with
   the authority before relying on it.
10. **Stay in your lane:** this skill finds and ranks problems; it hands deep work to specialist skills
    (see Handoffs) rather than re-doing their job badly.

## Workflow

1. **Classify** the proposal type and its maturity stage (concept, preliminary, detailed, bid/pitch,
   as-built). Judge against the stage: don't attack a napkin sketch for missing shop drawings
   (`references/templates.md` → stage checklist).
2. **State the review purpose:** what decision does this review inform, and who makes it?
3. **Steelman** it (3–5 lines).
4. **Pick lenses** from `references/lens-routing.md` (5–9 for a standard review). Always include:
   - **E. Change and interface** — what changed from the last proven version?
   - **B. Requirements** — are the claims verifiable?
   - **C. Safety / single point of failure** — for anything physical, automated or safety-related.
   - **S. Customer value ("squeeze-by-hand" test)** — for anything that must be sold or adopted.
5. **Attack** with the lens questions (`references/lens-bank.md`, 3–5 sharpest per lens) and the
   relevant personas (`references/personas.md`, usually 3–6). Add a pre-mortem pass: "It is a year
   later and this failed — why?" and a HAZOP-style deviation pass (`references/methods.md`).
6. **Probe biases** (`references/biases.md`): anchoring, sunk cost, optimism, planning fallacy,
   authority, normalisation of deviance. Test cost and time claims against a reference class.
7. **Grade** each finding with `references/severity-evidence.md`; for many findings run
   `scripts/ap_scorer.py`. Check the log with `scripts/findings_lint.py`.
8. **Quantify where it decides the verdict:** `scripts/tornado.py` (which assumption matters most),
   `scripts/mc_range.py` (P10/P50/P90 cost or duration), `scripts/pugh_matrix.py` (did it beat the
   obvious alternative?), `scripts/req_coverage.py` (untraced or vague requirements).
9. **Write the report** (`references/templates.md`): verdict, steelman, top findings, kill criteria,
   assumptions register, lens coverage, persona questions, handoffs.
10. **Offer the next move:** the cheapest test that could kill or confirm the riskiest assumption.

## Depth modes

| Mode | When | Output |
|---|---|---|
| Quick | Chat question, idea stage, "what do you think?" | Steelman, top 5 findings, 1 kill criterion, the biggest question to answer next |
| Standard (default) | A real proposal, pitch or design pack | Full report, 5–9 lenses, ≤10 findings, assumptions register |
| Full | Gate review, tender, investment, safety-critical | All relevant lenses, every persona, full log, scripts run, appendix |

## Verdicts

- **Proceed** — no Showstoppers or Majors open.
- **Proceed with conditions** — Majors with clear closure plans; list the conditions.
- **Rework** — a Showstopper with a known fix, or several Majors in one area.
- **Stop / rethink** — a Showstopper without a credible fix, or the value proposition fails.
Always give confidence (high / medium / low) and what evidence would change the verdict.

## Lens index (details in `references/lens-bank.md`)

| Engineering and delivery | Commercial and selling |
|---|---|
| A Technical feasibility and physics | S Customer problem and value |
| B Requirements traceability | T Buyer vs user vs approver |
| C Safety and hazards | U Market size |
| D Reliability and failure modes | V Competition and alternatives (incl. "do nothing") |
| E Change and interface (mandatory) | W Pricing and willingness to pay |
| F Manufacturability, buildability, supply chain | X Sales objections |
| G Cost, lifecycle cost, value | Y Go-to-market |
| H Maintainability and serviceability | Z Procurement, tenders, stakeholder buy-in |
| I Testability and verification | AA Pitch credibility |
| J Regulatory, codes, approvals | |
| K Environment and sustainability | |
| L Human factors and accessibility | |
| M Security and privacy | |
| N Scalability and performance | |
| O Schedule and delivery risk | |
| P Operations and handover | |
| Q Ethics and social impact | |
| R Legal and IP | |

## Finding format

```
[F3] S4 Showstopper · L2 Possible · Priority: ACT NOW · Evidence: Inferred
Where: Section 4.2, hanger-rod connection detail
Observation: The fabricator's two-rod substitution routes the upper walkway load through the lower
             box-beam connection.
Risk to: life safety; approval
Why: Connection load roughly doubles versus the original single-rod design; no recalculation shown.
Fix: Revert to the continuous rod or redesign the connection; get the engineer of record to sign
     the change.
Verify by: Connection capacity check under factored load; shop-drawing change log review.
```

## Handoffs (Not for this skill)

| Need | Use |
|---|---|
| Choosing between options, a deep pre-mortem, root cause | `decision-toolkit` |
| Doing hand calculations (stress, bolts, bearings, fatigue) | `mech-design-calcs` |
| FEA set-up and results checking | `fea-abaqus-tutor` |
| Code, app or AI-built software audit; security hardening | `vibe-code-audit`, `secure-builder` |
| Startup validation, unit economics, runway | `startup-ops-uae` |
| Visual design critique; web UX, speed, SEO | `design-fundamentals`, `web-ux-quality` |
| Construction programmes, delay analysis | `construction-programme-controls` |
| Quantities, pricing, supplier quotes | `uae-construction-estimating` |
| Running the project after approval | `project-delivery` |
| Checking a published claim or statistic | `research-fact-check` |
| Rewriting the proposal's prose | `clear-writing-editor` |

## Reference map

| File | Load when |
|---|---|
| `references/methods.md` | Choosing a review technique (FMEA, HAZOP, FTA, ATAM, DRBFM, VE, PR/FAQ, red team) |
| `references/lens-bank.md` | Running any lens — the full question bank |
| `references/lens-routing.md` | Picking lenses for a proposal type |
| `references/personas.md` | Role-playing stakeholders and their kill triggers |
| `references/severity-evidence.md` | Grading, priority rules, evidence grades, phrasing |
| `references/biases.md` | Bias probes, reference-class forecasting |
| `references/templates.md` | Report, findings log, kill criteria, assumptions register, stage checklists |
| `references/uae-pointers.md` | UAE codes, authorities and tender rules (dated — verify) |
| `references/case-studies.md` | Teaching cases: which lens would have caught famous failures |
| `references/sources.md` | Sources |

## Scripts (Python 3 standard library; each has `--selftest`)

| Script | Purpose |
|---|---|
| `scripts/ap_scorer.py` | Severity-first priority for a findings CSV/JSON; sorted log |
| `scripts/findings_lint.py` | Checks findings for location, evidence, fix, verify-by, generic phrasing, Note cap |
| `scripts/pugh_matrix.py` | Pugh or weighted scoring plus weight-sensitivity check |
| `scripts/req_coverage.py` | Flags requirements with no design element, no verification, or vague wording |
| `scripts/tornado.py` | Ranks assumptions by how much they swing the outcome |
| `scripts/mc_range.py` | Monte Carlo P10/P50/P90 for cost or duration, with reference-class uplift |
