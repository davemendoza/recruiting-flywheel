---
name: layer-4-orchestration/hiring-velocity-accelerator
description: >
  Predict whether a hiring strategy will hit your timeline and budget, and
  surface speed-vs-quality trade-offs and acceleration levers. Trigger on:
  "will this strategy hit my deadline", "speed up this hire", "what's the
  bottleneck", or after choosing a sourcing strategy, to validate feasibility.
tools: Read, Write
user_invocable: true
---

# Hiring Velocity Accelerator

**Purpose**: Predict if your hiring strategy will hit your timeline and budget. Identify speed vs quality trade-offs.

**When to use**: After choosing sourcing strategy, to validate feasibility.

## What It Does

Given your strategy, predicts:

1. **Timeline feasibility** — Will this strategy fill the role by your deadline?
2. **Quality forecast** — What's the predicted hire quality on this timeline?
3. **Cost forecast** — Will you stay in budget?
4. **Speed vs Quality trade-off** — To go faster, what quality do you sacrifice?
5. **Bottleneck identification** — Where will you likely stall?
6. **Acceleration levers** — What moves would speed this up?

## Example

**Scenario**: Need backend engineer in 30 days, $80k budget

**Strategy**: Direct hire + referral bonus

**Velocity Accelerator predicts**:
- **Timeline**: 65% probability of hire in 30 days. More likely 40-50 days.
- **Quality**: Expected to hire in top 60th percentile (good)
- **Cost**: $15k (under budget)
- **Bottleneck**: Screening speed (you're manual, takes time)
- **Speed lever 1**: "Use Autonomous Batch Runner to screen 500 candidates in 2 hours instead of 40" (adds 10 days to timeline)
- **Speed lever 2**: "Use headhunter for last 2 weeks if stalled" (adds $30k, 95% fill probability)
- **Recommendation**: "To hit 30 days: headhunter from day 1 (not fallback). Probability: 85%, cost: $45k total"

## Integration

Receives data from:
- **Sourcing Strategy Optimizer** — Strategy and sequencing
- **Your hiring history** — Historical fill times and costs
- **Market conditions** — How quickly candidates move in this market

Feeds into:
- **Hiring Motion Selector** — "This timeline not achievable, consider alternate motion"
- **Offer Dynamics Calculator** — "Tight timeline means offer needs to be compelling"
