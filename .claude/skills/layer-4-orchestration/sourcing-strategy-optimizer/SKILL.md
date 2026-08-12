---
name: layer-4-orchestration/sourcing-strategy-optimizer
description: >
  Recommend optimal sourcing channel priority and sequence based on role
  difficulty, market saturation, your past win rates, and timeline. Trigger
  on: "which channels should I prioritize", "optimize sourcing strategy", or
  at the start of hiring and whenever market conditions change.
tools: Read, Write
user_invocable: true
---

# Sourcing Strategy Optimizer

**Purpose**: Recommend optimal channel priorities and sequence based on role, market, and your history.

**When to use**: At the start of hiring, and continuously as market conditions change.

## What It Does

Analyzes:
- **Your success rate per channel** — Which channels delivered quality hires for THIS role family
- **Market conditions** — Is talent hot/cool? Are others hiring?
- **Timeline constraints** — Do you need to move fast?
- **Budget** — What can you afford?

**Recommends**:
1. **Primary channel** — "Start here (80% success rate for you)"
2. **Secondary channels** — "If primary stalls after 2 weeks, pivot to these"
3. **Timeline prediction** — "This sequence will fill in 45 days ±10 days"
4. **Expected response rate** — "Expect 12-15% response rate on primary channel"
5. **Budget allocation** — "Invest 60% in channel A, 30% in B, 10% in C"
6. **Fallback plan** — "If this isn't working by day 20, switch to this strategy"

## Example

**Role**: Backend engineer, Series A, 60-day timeline
**Your history**: Direct hire 75% success, Recruiter 60% success, Referral 95% success (but small pool)

**Sourcing Strategy Optimizer recommends**:
- **Day 1-10**: Referral push + warm outreach to network (85% success)
- **Day 10-30**: Direct LinkedIn searches + cold outreach (70% success)
- **Day 30-50**: Recruiter partner (if not filled) (60% success)
- **Day 50-60**: Contract-to-hire fallback (90% success)

**Predicted outcome**: 92% probability of hire in 60 days

## Integration

Receives data from:
- **Hiring Motion Selector** — "Chosen motion is direct hire"
- **Market Intelligence Scout** — "Market is warm, timeline is tight"
- **Your sourcing history** — Which channels worked for this role family

Feeds into:
- **Sourcing Strategy Generator** — Here's the order to execute
- **Autonomous Batch Runner** — Run these searches in this sequence
- **Hiring Velocity Accelerator** — "This strategy should hit timeline"
