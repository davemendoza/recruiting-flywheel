---
name: layer-1-foundation/job-seller
description: >
  Rewrite a job ad to sell the role and generate outreach hooks, built for
  in-house TA's actual legal obligations — pay transparency law compliance
  (CO/NY/CA/WA range disclosure), employer brand/EVP consistency, and
  internal referral surfacing — not just agency-style copywriting. Trigger
  on: "rewrite this job ad", "this JD reads boring", "give me outreach hooks
  for this role", or after Job Requirement Analysis, before the ad goes live.
tools: Read, Write
user_invocable: true
---

# Job Seller

**Purpose**: Most job ads are written to cover legal/HR requirements, not to
sell the role. This rewrites the ad to answer the candidate's real question —
"why would I leave what I'm doing now for this?" — while treating pay
transparency law and employer brand consistency as non-negotiable, not
optional polish.

**Why this differs from agency-style ad rewriting**: An agency's version of
this skill optimizes purely for conversion — whatever gets a response. An
employer has obligations an agency doesn't carry: legal salary-range
disclosure in states that require it, consistency with an approved employer
brand voice across every channel, and an internal referral program that
should see this req before or alongside external candidates. Skipping any of
these isn't a stylistic choice, it's a compliance or brand risk.

**When to use**: Right after Job Requirement Analysis, before the ad is
posted or the first outreach message is sent.

## What It Does

Takes the structured requirement (from Job Requirement Analysis) and produces:

1. **Pay transparency compliance check** — reads the `pay_transparency` block
   from Job Requirement Analysis. If the posting location legally requires a
   range disclosure and it's unresolved, this skill **blocks the ad from
   being finalized** until a range is supplied — this is not a style
   preference, it's a legal gate.
2. **Rewritten job ad** — leads with the interesting problem, not boilerplate
   responsibilities; states the comp range (compliant, and often converts
   better anyway); cuts requirement bloat down to what's actually gating.
3. **Employer brand/EVP consistency check** — flags language, tone, or claims
   that drift from the company's approved employer value proposition. A
   rewrite that reads great in isolation but contradicts what the career
   site says is a brand-trust problem, not a win.
4. **Outreach hooks** — 3-5 short, specific reasons a stranger would stop
   scrolling: the hard problem, the team's traction, the leader's track
   record, the scope of ownership.
5. **Internal referral surfacing** — before external outreach, flag the req
   to the internal referral program/employee network. In-house TA has a
   warm channel an agency doesn't; using it late (or not at all) is a real
   cost, not a neutral choice.
6. **Objection pre-empts** — the 2-3 things a strong passive candidate will
   realistically worry about, with a one-line answer to each.

## Workflow

1. Read Job Requirement Analysis output — `pay_transparency`, `comp_range`,
   `core_responsibilities`, `success_criteria_90d`, `known_failure_modes`.
2. **Gate check first**: if `pay_transparency.required_by_location == true`
   and `resolved == false`, stop and flag this back before drafting anything
   — don't let a compelling ad get written that can't legally be posted as-is.
3. Draft the rewritten ad: hook → what you'll own → what "great" looks like
   at 90 days → comp range (if compliant/available) → logistics → apply.
4. Run the employer brand/EVP consistency check against the company's stated
   brand voice (if a reference doc exists — see Files to Customize).
5. Extract 3-5 outreach hooks — each specific enough it couldn't be pasted
   into a different company's JD unchanged.
6. Flag the req for internal referral surfacing, alongside (not after)
   external sourcing prep.
7. Draft objection pre-empts based on what a candidate considering this move
   would realistically worry about.
8. Output all sections together so the job ad, outreach, and referral ask stay consistent.

## Example

```
PAY TRANSPARENCY GATE: Location = Denver, CO. CO Equal Pay for Equal Work Act
requires range disclosure. pay_transparency.resolved = false in Job
Requirement Analysis. BLOCKED — return to hiring manager for a range before
this ad can be finalized. [Ad and outreach drafted below assume this is resolved.]

WEAK (compliance-written): "We are seeking a Staff ML Engineer with 5+ years
experience in machine learning, strong communication skills, and a passion
for innovation."

SOLD (Job Seller output, range disclosed per CO law): "We're rebuilding
ranking from scratch — the current system caps out at 40M users and we're
past that. You'd own the new architecture end to end. $210K-$260K + equity.
90 days in: the new system is in shadow mode against production traffic."

EVP CHECK: Company brand voice emphasizes "ownership over process" — ad
copy matches. No drift flagged.

OUTREACH HOOKS:
1. "Rebuilding ranking from the ground up, not maintaining someone else's system"
2. "Team shipped [X] in 6 months — moves fast, ships real things"
3. "You'd own architecture decisions, not just implement someone else's spec"

INTERNAL REFERRAL: Flagged to #referrals-eng alongside external sourcing kickoff.

OBJECTION PRE-EMPTS:
- "Is this just another rewrite that never ships?" → shadow-mode milestone at 90 days, not a 2-year rewrite
- "Small team risk?" → [specific stability signal from req analysis]
```

## Integration

Receives from:
- **Job Requirement Analysis** — pay_transparency, comp_range, core_responsibilities, success_criteria_90d, known_failure_modes

Feeds into:
- **Channel-Specific Variant Generator** — outreach hooks become the seed content for per-channel variants
- **Sourcing Strategy Generator** — objection pre-empts inform which candidates are worth the outreach effort

## Files to Customize

- `playbooks/your-role-family.md` — save hooks/objections that actually got response, reuse next time
- `resources/employer-brand-voice.md` — your approved EVP language, so the consistency check has something real to check against
