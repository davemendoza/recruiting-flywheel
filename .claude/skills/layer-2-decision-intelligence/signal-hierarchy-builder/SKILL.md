---
name: layer-2-decision-intelligence/signal-hierarchy-builder
description: >
  Learn what signals actually predict success in YOUR hires, not generic
  assumptions. Builds a custom, weighted signal hierarchy from historical
  hiring data and updates it after every hire. Trigger on: "what signals
  predict our hires", "build a signal hierarchy", "why did we hire this
  person", or after every hire to capture what mattered.
tools: Read, Write
user_invocable: true
---

# Signal Hierarchy Builder

**Purpose**: Learn what signals actually predict success in YOUR hires, not generic assumptions.

**When to use**: After every hire, and when building new playbooks.

## What It Does

Converts generic rubric signals into personalized, predictive signal hierarchy:

**Before**: "Need: communication, systems thinking, 5+ years"
**After**: "In your context: Stripe/Figma/Anthropic background (92% success), shipped under deadline pressure (88% success), written architectural docs (85% success). Communication style doesn't predict success. Startup background actually hurts (3% success)."

## How to Use It

**After every hire you make:**

"Why did we hire Sarah? What surprised us? What signals mattered?"

Signal Hierarchy Builder captures:
- Signals they had (background, experience, skills)
- Signals they lacked (but we hired anyway)
- Interview performance vs. hire success
- What actually predicted 90-day performance

Over 5-10 hires in a role family, patterns emerge: "These signals predict success in YOUR environment."

## Example Output

```
BACKEND ENGINEER (Your Company)

Predictive Signals (ranked by impact):
1. Shipped in Rust (94% success rate, n=8)
2. Infrastructure optimization experience (88% success, n=7)
3. Concurrent systems background (85% success, n=6)
4. Prior at Vercel/Cloudflare/Stripe (82% success, n=9)
5. GitHub portfolio with active 3y+ (80% success, n=12)

Weak Signals (over-weighted by industry):
- Leetcode strength (NO correlation)
- Degree prestige (NO correlation)
- "Full-stack" experience (actually -5% correlation)

Risk Signals (watch for):
- Gap >1 year in employment history → 40% success
- Never shipped production system → 25% success
- Only green-field projects (no legacy/cleanup) → 35% success
```

## Integration

Receives data from:
- **Hiring Manager Feedback Loop** — "Why did this hire succeed/fail?"
- **Candidate Screener** — "Which candidates had these signals?"

Feeds into:
- **Sourcing Strategy Optimizer** — "Look for candidates with these signals"
- **Autonomous Batch Runner** — "Score candidates on these signals"
- **Interview Gate Predictor** — "Ask about these signals in interview"
- **Candidate Narrative Builder** — "Lead narrative with these signals"

## Files to Customize

- `playbooks/your-role-family.md` — Add predictive signals for each role
- `my-examples/signal-hierarchies.md` — Your past signal analyses
