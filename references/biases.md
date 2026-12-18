# Bias probes

| Bias | Probe | Counter |
|---|---|---|
| Anchoring | Is the estimate anchored to the first number, a target or the client's budget? | Re-estimate bottom-up or from a reference class before looking at the target |
| Sunk cost | Is it defended because of what's already spent? | "If we were starting today with what we know, would we choose this?" |
| Optimism bias / planning fallacy | Do costs and dates assume everything goes right? | Reference-class forecasting (below) |
| Strategic misrepresentation | Are estimates shaped to win approval? | Outside view plus accountability for the estimate |
| Groupthink / authority | Were dissenting views recorded? Did a senior voice overrule specialists? | Collect written objections before discussion; silent reading first |
| Normalisation of deviance | Is a known anomaly accepted because nothing bad has happened yet? | Treat repeated anomalies as findings; ask what margin they consumed |
| Confirmation bias | Were tests designed to pass? | Ask for the test that could fail it |
| Survivorship | Are success stories the only evidence? | Ask about the ones that failed |
| Novelty blindness | Is this beyond precedent (span, speed, scale, market) without new validation? | Demand evidence proportional to the novelty |

## Reference-class forecasting (outside view)

1. Pick a class of similar past projects (type, size, location, novelty).
2. Find their distribution of cost and schedule outcomes (overrun %, P50, P80).
3. Place the proposal in that distribution; adjust only for specific, evidenced differences.
4. Use the uplift in `scripts/mc_range.py --uplift` to see the effect on P50/P90.

Flyvbjerg's work on large projects shows overruns are the norm and the tails are fat, so a
proposal claiming to beat its reference class needs specific evidence for why.
