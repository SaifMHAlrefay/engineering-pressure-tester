# Review methods — what each catches and what to borrow

Use these as passes inside a review, not as ceremonies. Most failures slip through the **gaps**
between methods: an unreviewed change, an untested assumption, an overruled engineer, a customer
value never tested.

| Method | Core move | Catches best | Borrow |
|---|---|---|---|
| Phase/gate reviews (NASA SRR → PDR → CDR; DoD/INCOSE) | Entrance and success criteria per stage; earlier action items closed or with a closure plan | Immature requirements, missing interfaces, untraced margins, trade studies not done | Judge against the stage; track findings to closure |
| Design FMEA (AIAG-VDA 2019) | Function → failure mode → effect and cause; rate severity, occurrence, detection; priority from severity first | Component and function failures, weak controls | Severity-first priority; fix order: eliminate → prevent → detect |
| Fault tree analysis (FTA) | Top-down from an undesired event through AND/OR gates | Single points of failure, common-cause failures, fake redundancy | "What one thing, if wrong, defeats the system?" |
| HAZOP (IEC 61882) | Guide words on each design intent: NO/NOT, MORE, LESS, AS WELL AS, PART OF, REVERSE, OTHER THAN, EARLY/LATE, BEFORE/AFTER | Operational deviations in plant, MEP, workflows, data pipelines | A deviation pass on every key flow or function |
| Pre-mortem (Klein) | "A year from now it failed. Why?" | Failure stories politeness suppresses | One pass per review; deep version → `decision-toolkit` |
| Red teaming (UK MoD handbook; US Army red team practice) | Structured critical thinking for a decision maker: key-assumptions check, devil's advocacy, outside-in view, high-impact/low-probability | Groupthink, unexamined assumptions, competitor or adversary moves | Personas, assumptions register, outside view |
| Murder board | Hostile mock panel before the real one | Weak answers to predictable questions | "First three questions each stakeholder asks" |
| Working backwards (Amazon PR/FAQ, six-pager) | Write the launch press release and FAQ first; reviewers read silently, then question | Unclear customer benefit, missing economics, slide-hidden gaps | Press-release test: benefit in one paragraph |
| ATAM (SEI) | Quality-attribute scenarios against architecture decisions | Silent trade-offs in software and systems | Output categories: risks, non-risks, sensitivity points, trade-off points |
| AWS Well-Architected | Six pillars: operational excellence, security, reliability, performance efficiency, cost, sustainability | Cloud and software weaknesses | The software/AI lens pack |
| DFX (DFM, DFA, DFMA, design for service, test, reliability, sustainability, cost) | Design for each life-cycle stage | Works on paper; costly to make, inspect, fix or dispose of | Lenses F, H, I, K |
| Value engineering (SAVE job plan) | Information → function analysis → creative → evaluation → development → presentation | Gold-plating; cost without function; cuts disguised as VE | Function-worth probe: which features cost more than they deliver? |
| TRIZ contradictions | Name "improving X worsens Y" and resolve rather than compromise | Trade-offs hidden by "balanced" designs | Name every trade-off explicitly |
| Pugh concept selection | Score concepts against a datum: +, S, − | Proposals that never compared alternatives | "Did it beat the obvious alternative?" → `scripts/pugh_matrix.py` |
| DRBFM / GD³ (Toyota) | Good design (reuse proven), good discussion (review every change, new environment, interface), good dissection (inspect test results, even passes) | Failures introduced by change | Mandatory change-and-interface lens |

## HAZOP-style deviation pass (any domain)

For each key function or flow, ask what happens with:

| Guide word | Mechanical / MEP | Software / data | Business |
|---|---|---|---|
| NO / NOT | No flow, no power | No response, empty input | No customers sign |
| MORE / LESS | Over-pressure, under-cooling | Load spike, latency | Demand surge, slow sales |
| REVERSE | Back-flow | Rollback, replay | Refund wave |
| AS WELL AS / PART OF | Contamination, partial closure | Duplicate events, partial writes | Extra scope, partial delivery |
| OTHER THAN | Wrong fluid or part | Wrong user or tenant | Wrong buyer persona |
| EARLY / LATE, BEFORE / AFTER | Sequence and commissioning errors | Race conditions, ordering | Launch before approvals |

## Pre-mortem prompt

"It is [date + 12 months]. The [proposal] has failed badly. Write the three most likely stories of
why, each with the first warning sign we would have seen." Then turn each warning sign into a kill
criterion or a monitoring item.

Evidence note: Klein reports that prospective hindsight raises the number of reasons people generate
(the underlying 1989 study counted reasons, not their quality). Use it to widen the search, not as
proof of accuracy.
