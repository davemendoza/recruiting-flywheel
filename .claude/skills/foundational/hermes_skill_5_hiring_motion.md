# Hiring Motion Selector

Choose optimal hiring motion (direct hire vs contract vs referral vs advisor) based on market scarcity, timeline, budget, and your historical win rates.

## Workflow

**INPUT:** Job analysis + market intelligence + timeline/budget + historical hiring data

**OUTPUT:** Recommended motion + confidence score + alternatives

**PROCESS:**
1. Assess market scarcity (how many candidates exist vs how many you need?)
2. Evaluate constraints (timeline in days, budget ceiling, team stage)
3. Review historical win rates for this role family (which motion worked before?)
4. Identify if passive activation possible (do you have warm referral network for this?)
5. Calculate success probability per motion (90 days for direct, 30 for contract, etc.)
6. Flag risk factors (no referral network = avoid referral motion, tight timeline = avoid direct)
7. Recommend primary + fallback motions

## Integration Points

- **Market Intelligence Scout:** Feeds talent scarcity + hiring velocity
- **Autonomous Batch Runner:** Executes sourcing for recommended motion
- **Feedback Loop:** Tracks actual motion success (did recommendation work?)

## Output

```json
{
  "recommended_motion": "direct_hire / contract / referral / advisor",
  "confidence": 0.78,
  "success_probability": 0.78,
  "timeline_prediction_days": 60,
  "alternatives": [...],
  "risk_factors": [...]
}
```

## Cost Model

- Analysis per role: ~1k tokens
- Cached across team (same role family = same motion recommendation)

## Learning

After each hire, Feedback Loop records: Did recommended motion work? Did alternative succeed? Update success rates.
