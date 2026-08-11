# Interview Gate Predictor

Risk signals that predict interview no-shows, declined offers, failed technical screens. Flag candidates unlikely to convert before you schedule.

## Workflow

**INPUT:** Candidate profile + interview prep data + historical interview outcomes

**OUTPUT:** Risk assessment (no-show probability, offer decline probability, technical fail probability) + recommendations

**PROCESS:**
1. Extract risk signals (timezone/logistics, passive reluctance, competing offers visible, location constraints)
2. Analyze historical patterns (what types no-show? what types decline technical?)
3. Calculate no-show probability (timezone 3+ hours away = 15% risk, passive candidate = 25% risk)
4. Calculate offer decline probability (multiple competing offers visible = 60% decline risk)
5. Calculate technical screen fail probability (no shipped code proof = 40% risk)
6. Generate overall risk score (0-1)
7. Recommend interview prep (pre-screen questions, timezone accommodation, technical depth adjustment)

## Integration Points

- **Feedback Loop:** Tracks predicted vs actual (did our predictions hold?)
- **Hiring Velocity Accelerator:** Uses risk score to predict realistic conversion rates

## Output

```json
{
  "candidate": "...",
  "no_show_probability": 0.15,
  "offer_decline_probability": 0.25,
  "technical_fail_probability": 0.10,
  "overall_risk_score": 0.40,
  "recommended_prep": [...]
}
```

## Cost Model

- ~1k tokens per candidate
- Reused patterns (learning from historical interview data)

## Learning

Track: For each no-show/decline/technical failure, what was predicted risk? Update model quarterly.
