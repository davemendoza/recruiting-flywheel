# Signal Hierarchy Builder

Learn what signals actually predict YOUR hires. Build custom Signal Hierarchy from historical hiring data. Updates after every 5-10 hires. Replaces generic rubric with learned weights.

## Workflow

**INPUT:** Historical hiring data (hired/rejected candidates + profiles) + candidate signals

**OUTPUT:** Your Signal Hierarchy (learned weights per signal, confidence intervals, divergence from generic rubric)

**PROCESS:**
1. Ingest hiring history (candidates you hired vs rejected for this role family)
2. Extract signals (companies, schools, titles, skills, side projects, GitHub activity)
3. Calculate signal weight (Stripe background = 92% hire rate, Startup = 60%, etc.)
4. Build confidence intervals (high confidence if N > 10 data points)
5. Identify negative signals (Sales background = 3% hire rate)
6. Compare to generic rubric (where do your hires differ from standard expectations?)
7. Generate updated scoring weights for Autonomous Batch Runner

## Integration Points

- **Autonomous Batch Runner:** Uses Signal Hierarchy to weight scores (not just generic rubric)
- **ICP Builder:** Learns which tier thresholds actually predict success
- **Feedback Loop:** Triggers updates after every 5 new hires

## Output (Learns & Improves)

```json
{
  "role_family": "...",
  "signals": [
    { "signal": "Stripe background", "weight": 0.92, "sample_size": 15, "confidence": "high" },
    { "signal": "Sales background", "weight": 0.03, "sample_size": 8, "confidence": "medium" }
  ],
  "divergence_from_generic": "Generic rubric emphasizes degree, your hires don't care"
}
```

## Cost Model

- Computed once per 5-10 hires
- ~2-3k tokens
- Persisted for reuse across batch runs
- Feeding learned data back to Autonomous Batch Runner saves 40% tokens per batch

## Self-Improvement

Mandatory update after every 5 new hires. Track: Did this updated Signal Hierarchy predict next hire success better than previous version? Measure accuracy month-over-month.
