---
name: layer-4-orchestration/offer-dynamics-calculator
description: >
  Predict offer acceptance probability and calculate the optimal offer to
  maximize acceptance without overpaying. Trigger on: "will they accept this
  offer", "what should we offer", "avoid a bidding war", or before making any offer.
tools: Read, Write
user_invocable: true
---

# Offer Dynamics Calculator

**Purpose**: Predict offer acceptance rate and calculate optimal offer to maximize acceptance without overpaying.

**When to use**: Before making an offer to a candidate.

## What It Does

Analyzes candidate profile and predicts:

1. **Offer acceptance probability** — "82% likely to accept"
2. **Minimum acceptable salary** — Lowest they'll accept based on their trajectory
3. **Optimal offer range** — Sweet spot for acceptance + retention
4. **Risk factors** — What might cause them to decline
5. **Competing offers** — Are they likely interviewing elsewhere?
6. **Retention probability** — Will they stay 2+ years?
7. **Non-monetary levers** — Equity, title, flexibility, mission

## Example

**Candidate**: Sarah (backend engineer, ex-Stripe, $200k TC)

**Offer Dynamics Calculator predicts**:
- **Acceptance probability**: 78%
- **Minimum salary**: $190k (won't go below Stripe baseline)
- **Optimal range**: $220-240k (sweet spot for acceptance + retention)
- **Risk factors**:
  - Might get offer from Anthropic (75% probability, might offer $250k)
  - Leaving Stripe for founding stage (might reconsider if path unclear)
- **Non-monetary levers**:
  - Equity (1.0% would be strong signal)
  - Founder partnership (she values this, emphasize CEO)
  - Technical autonomy (her previous role had this, replicate)

**Recommendation**: "Offer $230k + 1.2% equity. Lead with founder partnership. Expect 78% acceptance. If Anthropic competing, move to $250k or add advisor role."

## Integration

Receives data from:
- **Candidate profile** — Background, previous compensation
- **Market Intelligence Scout** — What's market offering
- **Candidate Narrative Builder** — What drives this candidate
- **Your offer history** — What worked/didn't work before

Feeds into:
- **Hiring Manager** — Here's the offer to make
- **Feedback Loop** — Did prediction match reality?
