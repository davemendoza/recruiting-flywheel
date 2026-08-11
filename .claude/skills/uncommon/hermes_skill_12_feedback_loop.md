# Feedback Loop Capture

Close the loop. Every hiring outcome (hired, rejected, offer declined, offer accepted, 90-day success, 1-year performance) feeds back into Signal Hierarchy, Channel Performance, and Hiring Motion Effectiveness.

## Workflow

**INPUT:** Hire outcome (hired/rejected/offer declined/offer accepted/90-day/1-year performance)

**OUTPUT:** Feedback entry + trigger model updates (Signal Hierarchy after 5-10 new data points)

**PROCESS:**
1. Capture hire decision (hired or rejected, date, reason)
2. Log offer outcome (accepted? declined? counter-offer?)
3. Extract learnings (what signals predicted success? what surprised us?)
4. Update Signal Hierarchy (if 5+ new data points available)
5. Update Channel Performance (which channel brought them? did they convert?)
6. Update Hiring Motion Effectiveness (did recommended motion work?)
7. Document unexpected learnings (assumptions we were wrong about)
8. Trigger Autonomous Batch Runner calibration (update weights for next batch)

## Integration Points

- **Signal Hierarchy Builder:** Triggered after every 5 new hires
- **Autonomous Batch Runner:** Applies updated Signal Hierarchy weights
- **Channel Variant Generator:** Tracks response rate predictions vs actual
- **All skills:** Continuous learning cycle

## Output (Triggered Updates)

```json
{
  "candidate": "...",
  "outcome": "hired / rejected / offer_declined",
  "channel": "linkedin_outreach",
  "hiring_motion": "direct_hire",
  "signal_predictions_vs_actual": {
    "stripe_background": { "predicted": 0.92, "actual": "hired" },
    "shipped_code": { "predicted": 0.88, "actual": "hired" }
  },
  "unexpected_learnings": [...],
  "triggered_updates": ["Signal Hierarchy", "Channel Performance"]
}
```

## Cost Model

- Feedback capture: ~500 tokens
- Triggered updates: Signal Hierarchy rebuild (~2-3k tokens every 5-10 hires)

## Learning Loop (The Compounding Effect)

- Run 1: Generic rubric, no learning
- Run 2: Updated Signal Hierarchy, 35% better than Run 1
- Run 3: Updated Signal Hierarchy + Channel Performance, 50% better than Run 1
- Run 4+: Each cycle learns from all prior hires, system gets smarter

This is what separates exponential recruiting from static automation.
