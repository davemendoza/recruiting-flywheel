---
name: layer-3-engagement-intelligence/interview-gate-predictor
description: >
  Predict which candidates are likely to fail each interview stage and flag
  risks before scheduling, with suggested pre-screening questions. Trigger on:
  "will this candidate pass technical", "flag interview risks", or before
  scheduling any interview.
tools: Read, Write
user_invocable: true
---

# Interview Gate Predictor

**Purpose**: Predict which candidates will pass each interview stage. Flag risks before scheduling.

**When to use**: Before scheduling interviews.

## What It Does

Analyzes candidate signals and predicts:

1. **Phone screen pass rate** — Will they get past initial conversation?
2. **Technical gate pass rate** — Will they pass technical evaluation?
3. **Culture fit gate pass rate** — Will they fit your team?
4. **Offer acceptance probability** — If offered, will they accept?
5. **Risk signals** — What might derail this candidate
6. **Suggested questions** — What to ask to validate/invalidate signals

## Example

**Candidate**: Backend engineer, Stripe alumni, no shipping under deadline

**Interview Gate Predictions**:
- Phone screen: 92% pass (strong signal)
- Technical: 78% pass (Stripe means competent, but unknown deadline skills)
- Culture fit: 85% pass (Stripe cultural fit usually transfers)
- Offer acceptance: 81% (compensation might be blocker)
- Risk: Doesn't handle pressure well? Never shipped urgent fixes?
- Suggested questions:
  - "Tell about a time you shipped something under pressure at Stripe"
  - "How do you handle being on-call and urgent production issues?"

## Integration

Feeds into:
- **Candidate Narrative Builder** — "Here's what to listen for"
- **Hiring Manager prep** — "This person might fail technical, prepare fallback questions"

Receives from:
- **Signal Hierarchy Builder** — What signals predict success at each gate
- **Candidate Screener** — Candidate data and signals
- **Your hiring history** — Who passed each gate, who failed
