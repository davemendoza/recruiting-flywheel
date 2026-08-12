---
name: layer-2-decision-intelligence/hiring-motion-selector
description: >
  Choose the optimal hiring motion (direct hire, contract, advisor, or hybrid)
  based on your constraints and historical win rates. Trigger on: "what hiring
  motion should I use", "direct hire or contract", "how should I approach this
  hire", or at the start of any new hiring need before sourcing begins.
tools: Read, Write
user_invocable: true
---

# Hiring Motion Selector

**Purpose**: Choose the optimal hiring motion (direct hire, contract, advisor, etc.) based on your constraints and historical win rates.

**When to use**: At the start of a new hiring need. Helps you decide whether to hire directly, use contracting, engage advisors, or hybrid approaches.

## What It Does

Given a role, your constraints (timeline, budget, urgency), and your hiring history, Hiring Motion Selector recommends:

1. **Primary motion** — What approach is most likely to succeed for THIS role in THIS market
2. **Success probability** — Based on your history with similar roles
3. **Timeline prediction** — How long this motion typically takes
4. **Budget implications** — Estimated spend based on your past hiring costs
5. **Risk factors** — What could derail this motion for this specific role
6. **Fallback motion** — If primary motion stalls, what's plan B

## How to Use It

**You say**: "I need to hire a VP Sales in 60 days with $100k budget. I've hired 3 VPs in the past."

**Hiring Motion Selector**:
- Analyzes your 3 past VP hires (timeline, cost, success)
- Checks current market for VP Sales availability
- Recommends: "Direct hire + headhunter (your past success rate: 80%, avg time 45 days, avg cost $85k)"
- Alternative: "Contract first (90% probability, 20 days, $30k), then convert"
- Risk: "VP Sales market is tight right now. If this stalls by day 30, pivot to headhunter + equity negotiations"

## The Data It Learns From

1. **Your hiring history** — Every role you've filled
   - Motion used (direct, contract, advisor, referral)
   - Time to fill
   - Cost
   - Success rate (hire retention)
   - Why it worked or didn't

2. **Your team patterns** — How different hiring motions work for different role levels
   - IC vs manager vs director vs C-suite
   - Engineering vs sales vs ops
   - Startup vs scale vs enterprise

3. **Your constraints** — What you've optimized for
   - Speed vs quality trade-off
   - Budget availability
   - Willingness to use contractors vs permanent

4. **Market signals** — Current hiring difficulty for this role
   - How many competitors are hiring for this role
   - Typical offer premiums
   - Available talent pool size

## Feedback Loop

After the hire (accept, decline, or convert):
- "What motion did we use?"
- "How long did it take?"
- "What was the cost?"
- "Is the hire still here?"

Hiring Motion Selector updates its success probability model.

## Example Playbook Entry

```markdown
### VP Sales (Series B SaaS)

**Motion**: Direct hire + executive recruiter
**Timeline**: 60-90 days
**Budget**: $80-120k
**Success Rate (your history)**: 80% (2 of last 2 hired via this motion stayed)

**Fallback**:
- Day 30 checkpoint: If no offers, pivot to contract + equity
- Day 45 checkpoint: If still stalled, expand to interim + internal candidate development

**Risk Signals**:
- "Salary expectation >$250k" → increase budget to $150k
- "No startup experience" → train on SaaS dynamics
```

## Files to Customize

- `playbooks/your-role-family.md` — Add your hiring history per role type
- `my-examples/past-motions.md` — Document what worked for you

## Integration

Feeds data to:
- **Sourcing Strategy Optimizer** — "This motion needs candidates from X channel"
- **Market Intelligence Scout** — "Market is tight, might need premium offer"
- **Hiring Velocity Accelerator** — "This motion will hit your timeline"

Receives data from:
- **Hiring Manager Feedback Loop** — "Did this motion succeed? Why?"
- **Signal Hierarchy Builder** — "What signals predict success in this motion?"
