# Autonomous Batch Runner

Chain sourcing → enrichment → scoring → ranking without manual handoff. Run 500+ candidates, automatically flag top 30. Applies Signal Hierarchy weights, not generic rubric.

## Workflow

**INPUT:** Sourcing results (LinkedIn export, GitHub handles, Boolean search results) + cached rubric + learned Signal Hierarchy

**OUTPUT:** Ranked candidate list, top 30 flagged, tier distribution, batch quality score

**PROCESS:**
1. Import candidate list (bulk export or API)
2. Enrich each candidate (public profile links, GitHub, recent activity, proof of signal)
3. Score against rubric
4. Apply learned Signal Hierarchy weights (not generic rubric)
5. Rank by composite score
6. Flag top 30 for manual review
7. Generate batch report (tier breakdown, anomalies, quality score)
8. Create candidate dossiers (evidence per candidate)

## Orchestration (Cost Discipline)

- **Single enrichment call** per candidate (not per skill)
- **Cached ICP + Signal Hierarchy** (reused across all 500 candidates, 75% token savings)
- **Parallel scoring** (all candidate scores computed in one pass, not sequentially)
- **Evidence extraction** (proof-of-signal validation, not just claims)

## Output

```json
{
  "batch_size": 500,
  "top_candidates": [
    { "name": "...", "score": 0.88, "tier": "Strong Yes", "signals": [...], "risk_flags": [] }
  ],
  "tier_distribution": { "strong_yes": 30, "yes": 120, "maybe": 250, "no": 100 },
  "batch_quality_score": 0.72,
  "api_cost": "$8.50"
}
```

## Cost Model

- Enrichment: $0.05-0.10 per candidate (cached for repeating profiles)
- Scoring: $0 (uses cached rubric + Signal Hierarchy)
- Parallel orchestration: $5-10 total for 500 candidates
- Sequential equivalent: $50-75 (no caching, no parallelization)
- **Savings: 67% API cost, 75% tokens**

## Integration

- **Feedback Loop:** After each hire decision, batch quality score updates (did top 30 produce offers? did they convert?)
