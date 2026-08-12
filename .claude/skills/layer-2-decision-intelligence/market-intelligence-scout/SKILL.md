---
name: layer-2-decision-intelligence/market-intelligence-scout
description: >
  Analyze market conditions for a role and predict hiring difficulty, timeline,
  and offer requirements. Trigger on: "what's the market like for this role",
  "how hard will this be to fill", "competitor hiring analysis", or at the start
  of hiring to set realistic expectations before committing to a timeline.
tools: Read, Write, WebSearch
user_invocable: true
---

# Market Intelligence Scout

**Purpose**: Analyze market conditions for a role and predict hiring difficulty, timeline, and offer requirements.

**When to use**: At the start of hiring to understand market conditions and set realistic expectations.

## What It Does

Given a role title and seniority level, Market Intelligence Scout provides:

1. **Market saturation** — How many competitors are hiring for this exact role right now
2. **Talent availability** — Estimated % of market in passive search (vs actively looking)
3. **Salary trends** — Typical offer range + movement direction (↑ or ↓)
4. **Competitive threats** — Which companies are hiring for this role (might be poaching your candidates)
5. **Timeline realism** — Historical fill times for this role in current market
6. **Offer premium required** — How much above baseline you need to compete
7. **Skill scarcity signals** — Which sub-skills are hardest to find

## How to Use It

**You say**: "I'm hiring a founding engineer in SF, Series A company, 2026"

**Market Intelligence Scout** analyzes:
- Current LinkedIn hiring volume for "founding engineer"
- Recent salary reports (Levels.fyi, Blind, market data)
- Competitor hiring announcements (Crunchbase, LinkedIn)
- Talent pool estimates (how many qualified candidates exist)

**Output**:
- "Market heat: WARM (8/10). 15 companies hiring founding engineers in SF right now."
- "Passive candidates: ~20% (most are either employed or already interviewing)"
- "Salary range: $180-250k + 0.5-1.5% equity. Market moved up 8% YoY."
- "Competitors poaching: Stripe, Anthropic, Figma (all hiring founding/early eng)"
- "Realistic fill time: 60-90 days (market-dependent). You've done this in 45 days before because strong network."
- "Offer premium: +15% above baseline to compete with Stripe brand."
- "Scarcity signals: Kubernetes + ML infra experience (very scarce), Gen AI architecture (scarce), async systems design (available)"

## The Data It Learns From

1. **Market data** — Salary reports, hiring announcements, LinkedIn data
2. **Your history** — Past fill times, offer acceptance rates
3. **Competitive landscape** — Who's hiring, what they're offering
4. **Talent pool health** — Skill availability, geographic signals

## Integration

Feeds into:
- **Hiring Motion Selector** — "Market is hot, recommend headhunter + premium offer"
- **Sourcing Strategy Optimizer** — "Channel priority: personal network > direct outreach > recruiter"
- **Offer Dynamics Calculator** — "Salary floor should be $190k based on market"

Receives data from:
- **Hiring Manager Feedback Loop** — "We offered X, they accepted/declined" (informs future predictions)
