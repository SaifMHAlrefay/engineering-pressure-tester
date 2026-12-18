# Lens bank

Pick 3–5 of the sharpest questions per lens for the proposal in front of you. Rewrite them in the
proposal's own terms — generic questions are a failure.

## Contents
Engineering and delivery: A Feasibility · B Requirements · C Safety · D Reliability · E Change and
interface · F Manufacturability/buildability · G Cost · H Maintainability · I Testability ·
J Codes and approvals · K Sustainability · L Human factors · M Security · N Scalability ·
O Schedule · P Operations · Q Ethics · R Legal and IP
Commercial: S Value · T Buyer vs user · U Market · V Competition · W Pricing · X Objections ·
Y Go-to-market · Z Procurement and tenders · AA Pitch credibility

---

## A. Technical feasibility and physics
- What principle makes it work, and what is the governing limit (strength, energy, heat transfer,
  flow, bandwidth, latency, attention span)?
- Does a back-of-envelope estimate agree with the claimed performance within an order of magnitude?
  (Run the actual calculation with `mech-design-calcs`.)
- What is the margin on the critical parameter, and at what load or condition does it reach zero?
- Is any claim better than the best existing solution? What new mechanism explains it?
- Which dynamic, resonance, fatigue, thermal, transient or feedback effects would a static analysis
  miss?

## B. Requirements traceability and ambiguity
- Is each requirement verifiable — a number with a test method — or does it say "robust", "fast",
  "user-friendly", "approximately" or "to be decided"?
- Does every feature trace to a requirement, and every requirement to a feature and a check?
- Who owns each requirement? Which conflict?
- What is explicitly out of scope?

## C. Safety and hazards
- What is the worst credible harm to people, property or environment, and how many independent
  barriers stand between normal operation and it?
- Run the deviation guide words on key flows (`methods.md`).
- Is there a single point of failure whose malfunction the operator cannot detect?
- Was a safety concern raised and overruled? On what new evidence?
- Order of controls: remove the hazard by design → guard or protect → warn and train.

## D. Reliability and failure modes
- Top three failure modes, their causes, and the control that prevents or detects each.
- Does any operating condition sit outside the tested or experienced envelope?
- What happens on degraded operation: power loss, network loss, partial failure, sensor fault?
- What wears out first, and what is the expected life?

## E. Change and interface (mandatory)
- What changed versus the last proven design, supplier, material, site, code edition, software
  version or use environment?
- Was every change re-analysed — including contractor substitutions, shop-drawing changes and
  "equivalent" products?
- Which interfaces (mechanical, electrical, data, contractual, organisational) cross team boundaries,
  and who owns each?

## F. Manufacturability, buildability and supply chain
- Can it be made or built with available processes, tolerances, access, lifting and sequence at the
  target volume? Which tolerance is tightest, and why?
- How many parts, fasteners or trades — can any be combined or removed?
- Which items are single-source, long-lead, or need import conformity certificates?
- Can it be assembled or installed only one way (mistake-proofing)?

## G. Cost, lifecycle cost and value
- What is the cost basis: quote, benchmark, parametric, or guess? What class of estimate?
- What does a reference class of similar projects say about overruns? (`biases.md`)
- Operating, energy, maintenance, downtime and end-of-life cost over the life — not just capex.
- Which features cost more than the function they deliver?
- Is there contingency, and is it sized to the risks rather than a round number?

## H. Maintainability and serviceability
- Can a technician reach, diagnose and replace the most likely failed part without special tools or
  demolition?
- Spares, mean time to repair, maintenance intervals — stated and realistic?
- Who maintains it after handover, with what skills and documents?

## I. Testability and verification
- How is each key requirement verified (test, analysis, inspection, demonstration), and when?
- What is the cheapest test that could kill the idea this week?
- Which failure modes cannot be tested before deployment, and what monitoring covers them?
- Were passing tests inspected too (hidden near-misses)?

## J. Regulatory, codes and approvals
- Which codes govern this, in which edition, and who approves it?
- Is anything a deviation needing an alternative or performance-based approval?
- Which certificates, permits, listings or type approvals are on the critical path?
- UAE pointers: `uae-pointers.md` (verify editions with the authority).

## K. Environment and sustainability
- Embodied and operational energy and carbon, water, waste, end-of-life route.
- Does a lower-impact option deliver the same function?
- Which green-building rating, client ESG or regulatory targets apply?

## L. Human factors, ergonomics and accessibility
- What will a tired, untrained or rushed user do wrong, and what happens then?
- Does the operator get clear feedback when automation acts — and can they override it?
- Physical, visual and cognitive accessibility (web: WCAG; deep review → `web-ux-quality`).

## M. Security and privacy (where relevant)
- Assets, attackers, entry points, worst-case breach.
- What personal data is collected, and is it needed?
- Deep review → `secure-builder` / `vibe-code-audit`.

## N. Scalability and performance
- What breaks first at 10× and 100× load, users, units or sites?
- Which costs scale linearly, and which step up?

## O. Schedule and delivery risk
- Critical path; activities with no float.
- Dependencies outside the team's control: approvals, long-lead items, third parties, weather,
  Ramadan and summer working-hour limits.
- Reference-class duration overrun. Deep review → `construction-programme-controls`, `project-delivery`.

## P. Operations and handover
- Who runs it day to day? Runbook, monitoring, alarms, incident response?
- Commissioning, handover, training, documentation and warranty plans?

## Q. Ethics and social impact
- Who bears the risk, and who gets the benefit?
- Could it be misused, exclude a group, or harm third parties (including bystanders)?

## R. Legal and IP
- Freedom to operate: patents, licences, trademarks, asset and music rights.
- Who owns what is created? Liability, warranty and limitation clauses?

---

## S. Customer problem and value
- Who has this problem, how painful is it, and what do they do today?
- **Squeeze-by-hand test:** can the customer get most of the value without the product?
- Can the benefit be stated in one press-release paragraph?

## T. Buyer vs user vs approver
- Who pays, who uses, who approves, who can veto — and do their incentives line up?

## U. Market size
- Bottom-up: reachable customers × realistic price × adoption. Derived or asserted?
- Deep validation → `startup-ops-uae`.

## V. Competition and alternatives
- Direct competitors, substitutes, the in-house option, and **do nothing**.
- Why switch, and what does switching cost the customer?

## W. Pricing and willingness to pay
- Evidence for the price: pre-orders, letters of intent, pilots, comparable prices?
- Unit economics at that price.

## X. Sales objections
Pre-answer the seven root causes: price/budget, timing, authority, need, trust, competitor,
**status quo** (usually the strongest competitor — what makes inaction expensive?).

## Y. Go-to-market
- Channel, sales cycle length, acquisition cost, and the first ten named customers.

## Z. Procurement, tenders and stakeholder buy-in
- Technical compliance first: does the submission comply with every specification item? Any
  modification, omission or substitution of a tender item?
- Qualifications and reservations the client will push back on or price against you.
- Is there a technical pass mark or weighting before price is opened?
- Is any value-engineering alternative offered separately from the compliant base bid?
- Who champions this inside the client, and what does the consultant risk by recommending it?
- Method statement: sequence, temporary works, plant, access, safety, quality and approvals covered?

## AA. Pitch credibility
- Which claims are verified, inferred, or aspirational?
- Is there one number that, if wrong, collapses the case?
- Does the team's track record match the execution risk?
