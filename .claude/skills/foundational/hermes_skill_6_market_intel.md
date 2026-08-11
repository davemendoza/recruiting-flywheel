# Market Intelligence Scout

Actual salary benchmarks per role/level/geography. Talent scarcity signals. Hiring velocity. Competitive hiring pressure. Guides offer strategy and motion selection.

## Workflow

**INPUT:** Role title + level + geography + skill requirements

**OUTPUT:** Market intelligence report (salary band, scarcity score, fill time prediction, offer guidance)

**PROCESS:**
1. Pull salary benchmarks (Levels.fyi, Blind, PayScale, recent company posts)
2. Assess talent scarcity (volume of profiles matching on LinkedIn/GitHub)
3. Identify hiring velocity (who else is recruiting? at what rate?)
4. Flag market anomalies (over-offering for scarce talent, under-offering for abundant)
5. Predict fill time based on scarcity + velocity
6. Generate offer guidance (premium required vs standard vs below-market)

## Integration Points

- **Hiring Motion Selector:** Uses scarcity to inform motion choice
- **Autonomous Batch Runner:** Uses market data for candidate prioritization
- **Feedback Loop:** Tracks if salary prediction matched actual offer + acceptance

## Output

```json
{
  "salary_band": { "p10": X, "p50": Y, "p90": Z },
  "currency": "USD",
  "geography": "...",
  "talent_scarcity_1to10": 8,
  "fill_time_prediction_days": 60,
  "competitive_pressure": "high/medium/low",
  "offer_guidance": "premium_required / standard / below_market"
}
```

## Cost Model

- Per-role analysis: ~2k tokens
- Cached for 90 days
- Reused for all candidates in batch

## Learning

Track: Did our salary prediction match final offer? Did prediction correlate with acceptance rate? Update models quarterly.
