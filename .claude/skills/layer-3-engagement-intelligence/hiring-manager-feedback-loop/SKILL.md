---
name: layer-3-engagement-intelligence/hiring-manager-feedback-loop
description: >
  Capture hire outcomes (offer accepted/declined, hire performed/retained) and
  feed that data back into Signal Hierarchy, Hiring Motion Effectiveness, and
  Channel Performance. Trigger on: "capture what we learned from this hire",
  "log this hiring decision", or after every hire outcome, good or bad.
tools: Read, Write
user_invocable: true
---

# Hiring Manager Feedback Loop

**Purpose**: Capture hire outcomes and feed data back into Signal Hierarchy, Motion Effectiveness, and Channel Performance.

**When to use**: After every hire (offer accepted, offer rejected, hire performed, hire retained).

## What It Does

Captures feedback at multiple stages:

**Offer Decision** (Immediate):
- "Why did we hire/not hire this candidate?"
- "Which signals predicted the decision?"
- "Any surprises during interview?"

**30-Day Outcome**:
- "How is this hire performing?"
- "Did predicted signals hold true?"
- "Any unexpected strengths/weaknesses?"

**90-Day Outcome**:
- "Are they ramped? Productive?"
- "Cultural fit accurate?"
- "Any performance issues?"

**6-Month & 1-Year**:
- "Still employed? Retained?"
- "Career trajectory as expected?"
- "Would we hire them again?"

## How to Use It

**After offer acceptance/rejection**:

"Capture feedback on Sarah (backend engineer, hired)"
- Why: "Technical depth + infrastructure experience + Stripe cultural fit"
- Predicted signals that mattered: "Rust experience, infrastructure optimization"
- Surprises: "More leadership-oriented than expected (positive)"

**System then updates**:
- Signal Hierarchy: Adds Sarah's success to "Rust + infrastructure" signal confidence
- Channel Performance: LinkedIn outreach worked (notes this)
- Hiring Motion: Direct hire + referral was effective (notes this)
- Next Role: Sourcing Strategy for next backend engineer now emphasizes leadership + infrastructure

## Integration

Receives from:
- **Hiring Manager input** (manually after hire decision)
- **System feedback** (Interview Gate Predictor accuracy)

Feeds into:
- **Signal Hierarchy Builder** — Updates predictive signals
- **Sourcing Strategy Optimizer** — Adjusts channel priorities
- **Hiring Motion Selector** — Updates motion success rates
- **Batch Cohort Analyzer** — Adds to pattern data
- **Offer Dynamics Calculator** — Adjusts offer strategy

## Files to Update

- `playbooks/your-role-family.md` — Add what worked
- `feedback-log.md` — Track all hire outcomes over time
