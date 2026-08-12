---
name: layer-1-foundation/job-seller
description: >
  Rewrite a job ad to actually sell the role, and generate outreach hooks
  candidates will respond to — the difference between a job posting written
  for compliance and one written to convert. Trigger on: "rewrite this job
  ad", "this JD reads boring", "give me outreach hooks for this role", or
  after Job Requirement Analysis, before the ad goes live or outreach starts.
tools: Read, Write
user_invocable: true
---

# Job Seller

**Purpose**: Most job ads are written to cover legal/HR requirements, not to
sell the role. This skill rewrites the ad to answer the candidate's real
question — "why would I leave what I'm doing now for this?" — and extracts
reusable hooks for cold outreach.

**When to use**: Right after Job Requirement Analysis, before the ad is
posted or the first outreach message is sent.

## What It Does

Takes the structured requirement (from Job Requirement Analysis) and produces:

1. **Rewritten job ad** — leads with the interesting problem, not the boilerplate
   responsibilities list; states comp range if allowed; cuts requirement bloat
   down to what's actually gating.
2. **Outreach hooks** — 3-5 short, specific reasons a stranger would stop
   scrolling: the hard problem, the team's traction, the founder/leader's
   track record, the scope of ownership.
3. **Objection pre-empts** — the 2-3 things a strong passive candidate will
   worry about (comp, stage risk, scope creep) with a one-line answer to each.

## Workflow

1. Read the Job Requirement Analysis output — especially core_responsibilities,
   success_criteria_90d, and known_failure_modes (failure modes often reveal
   what's genuinely hard/interesting about the role).
2. Draft a rewritten ad: hook (1-2 sentences on the real problem) → what
   you'll own → what "great" looks like at 90 days → comp/logistics → apply.
3. Extract 3-5 outreach hooks from the same material — each one specific
   enough that it couldn't be pasted into a different company's JD unchanged.
4. Draft objection pre-empts based on what a candidate considering this move
   would realistically worry about.
5. Output all three sections together so outreach and the job ad stay consistent.

## Example

```
WEAK (compliance-written): "We are seeking a Staff ML Engineer with 5+ years
experience in machine learning, strong communication skills, and a passion
for innovation."

SOLD (Job Seller output): "We're rebuilding ranking from scratch — the
current system caps out at 40M users and we're past that. You'd own the
new architecture end to end, with a team that shipped [specific past win]
in 6 months. 90 days in: the new system is in shadow mode against production
traffic."

OUTREACH HOOKS:
1. "Rebuilding ranking from the ground up, not maintaining someone else's system"
2. "Team shipped [X] in 6 months — moves fast, ships real things"
3. "You'd own architecture decisions, not just implement someone else's spec"

OBJECTION PRE-EMPTS:
- "Is this just another rewrite that never ships?" → shadow-mode milestone at 90 days, not a 2-year rewrite
- "Small team risk?" → [specific stability signal from req analysis]
```

## Integration

Receives from:
- **Job Requirement Analysis** — core_responsibilities, success_criteria_90d, known_failure_modes

Feeds into:
- **Channel-Specific Variant Generator** — outreach hooks become the seed content for per-channel variants
- **Sourcing Strategy Generator** — objection pre-empts inform which candidates are worth the outreach effort

## Files to Customize

- `playbooks/your-role-family.md` — save hooks/objections that actually got response, reuse next time
