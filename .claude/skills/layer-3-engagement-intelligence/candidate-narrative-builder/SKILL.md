---
name: layer-3-engagement-intelligence/candidate-narrative-builder
description: >
  Create the story interviewers need about each candidate — trajectory, fit
  hypothesis, risk profile, and validation questions — beyond a rubric score.
  Trigger on: "build a narrative for this candidate", "what should interviewers
  know before talking to them", or after screening, before interviews are scheduled.
tools: Read, Write
user_invocable: true
---

# Candidate Narrative Builder

**Purpose**: Create the story interviewers need about each candidate, beyond just a score.

**When to use**: After screening candidates, before interviews. Gives hiring managers context about who they're talking to.

## What It Does

Instead of: "Candidate scored 7.2/10 on our rubric"

Provides:
1. **The trajectory story** — "Shipped at Meta, scaled to 100M users, then went to early-stage to build from scratch. Pattern: climbs mountains."
2. **Why they want this role** — "They've done scale-up work, now drawn to founders who think differently. Your CEO is exactly that archetype."
3. **Fit hypothesis** — "If they want autonomy + impact + founder partnership, they'll love this. If they want brand prestige or lowest risk path, they'll leave."
4. **Risk profile** — "Track record: stays 2-3 years. Leaves when problem is solved. Set expectations on what 'done' looks like."
5. **Validation questions** — "Ask about X (signal you're checking), Y (depth signal), Z (commitment signal)"
6. **Prediction** — "Based on your team + role, 72% chance they stay 2+ years. 85% chance they perform well. Risk: might leave if strategic direction shifts."

## How to Use It

**Scenario**: 10 candidates scored. Now you're scheduling interviews.

**You say**: "Build narratives for these 10 candidates so my interviewers know what to listen for"

**Candidate Narrative Builder**:
- Reviews each candidate's background
- Identifies trajectory patterns
- Maps to your role, team, company stage
- Generates: narrative story, fit hypothesis, risk profile, interview questions

**Interviewer gets**: 1-page narrative per candidate instead of a scorecard.

## The Data It Learns From

1. **Candidate backgrounds** — Career trajectory, roles held, companies, impact
2. **Your company** — Stage, CEO archetype, team culture, growth model
3. **Past hire outcomes** — Which candidates succeeded, which didn't, why
4. **Interview decisions** — What signals interviewers actually cared about (vs what they said they cared about)

## Example Narrative

```markdown
## Candidate: Sarah (8.1/10 on rubric)

### Trajectory
Meta (3 yrs: IC→Tech Lead) → Mistral (1.5 yrs: co-founder, raised $400M) → Seeking next

**Pattern**: Climber + Builder. Stays 2-3 years, then moves to next mountain.

### Why This Role
- Attracted to founders who think differently (matches your CEO pattern)
- Wants to "build the hard thing, not just scale it"
- Leaving Mistral because "it's now a scaling problem, not a building problem"
- This role is exactly: early hard problem, founder partnership

### Fit Hypothesis
**Strong fit if**: You value technical thinking + founder partnership + 2-3 year commitment

**Risk if**: You need 5+ year stability OR she's seeking highest prestige (Anthropic likely competing)

### Risk Profile
- **Likelihood to stay 2+ years**: 78% (based on past patterns)
- **Performance prediction**: 88% (technical depth + scale experience match)
- **Offer acceptance probability**: 72% (compensation might be blocker)

### What Interviewers Should Listen For
1. **Validate founder partnership**: "Tell me about working directly with founders. What made Mistral work?" (Look for: respect for founder judgment, ability to disagree)
2. **Probe building phase commitment**: "This role is 2-3 years of hard building before we scale. How do you feel about that timeline?" (Look for: honest signal of boredom risk)
3. **Sense autonomy expectations**: "You had significant autonomy at Mistral. Here you'll have some, but CEO makes final calls. How do you navigate that?" (Look for: ego check)

### Prediction
- Will likely accept offer: 72%
- Will perform well: 88%
- Will stay 2+ years: 78%
- Risk: Might get bored during scaling phase (1.5 year cliff)

### Recommended Offer Strategy
- Emphasize founder partnership and autonomy
- Set 2-3 year milestones ("By year 2, this should be scalable")
- Consider equity vesting cliff at 2.5 years to align with her typical tenure
```

## Integration

Receives data from:
- **Candidate Screener** (Layer 1 + enhanced) — Scores and evidence
- **Interview Gate Predictor** — "Watch out for X signal"
- **Signal Hierarchy Builder** — "These signals predict success in your environment"

Feeds data to:
- **Hiring Manager Feedback Loop** — "Did this narrative predict outcome?"
- **Offer Dynamics Calculator** — "What offer would this candidate accept?"

## Files to Customize

- `my-examples/past-narratives.md` — Narratives you wrote that were accurate
- `playbooks/your-role-family.md` — What narratives matter for this role family
