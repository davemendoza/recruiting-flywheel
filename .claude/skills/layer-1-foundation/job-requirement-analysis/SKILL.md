---
name: layer-1-foundation/job-requirement-analysis
description: >
  22-dimension structured breakdown of a job requirement, built for in-house
  Talent Acquisition — not agency intake. Turns a JD or hiring manager
  conversation into a structured requirement object that ties into internal
  leveling, budget/headcount approval, and the company's own interview loop,
  not a generic market-rate guess. Feeds ICP Builder, Sourcing Strategy
  Generator, and every downstream Layer 2-4 skill. Trigger on: "analyze this
  job requirement", "break down this JD", "what am I actually hiring for", or
  when a JD/role description is shared and no structured analysis exists yet.
tools: Read, Write
user_invocable: true
---

# Job Requirement Analysis

**Purpose**: Convert a job description or hiring manager conversation into a
structured, 22-dimension requirement object. Nothing downstream in the
Flywheel should run against a raw JD — it should run against this analysis.

**Why this differs from agency-style JD intake**: An agency's version of this
step stops at "what does the client want." In-house TA has obligations an
agency doesn't — internal leveling equity, budget/headcount approval chains,
backfill-vs-net-new classification, and a specific interview loop the company
already runs. Skipping those isn't a shortcut, it's a gap that surfaces later
as a bad offer, a pay-equity complaint, or a headcount clawback.

**When to use**: First step for any new role. Re-run when a hiring manager
materially changes scope (level, must-haves, comp) mid-search.

## The 22 Dimensions

**Role definition**
1. **Title(s)** — internal title + how other companies title the same function (for sourcing, not the offer letter)
2. **Reports to** — role and seniority of the manager
3. **Team / org context** — team size, function, where it sits in the org
4. **Internal level mapping** — the company's own leveling framework (e.g. L4/L5, IC3/IC4), not a market-rate guess — pull from the internal job architecture if one exists
5. **Core responsibilities** — the 3-5 things this person is actually accountable for
6. **Must-have skills** — hard requirements, evidence-mappable (not vibes)
7. **Nice-to-have skills** — plus signals, never gating
8. **Disqualifiers** — explicit reasons to reject (stated by hiring manager, not inferred)

**Compliance & equity**
9. **Compliance flags** — protected-class language, age-proxy phrasing, degree requirements to scrub
10. **Pay transparency requirement** — does the posting location trigger a legal salary-range disclosure obligation (e.g. CO, NY, CA, WA)? This is a binding employer requirement, not an optional courtesy — flag it explicitly, don't assume it's covered elsewhere
11. **Internal pay-equity band** — the comp range for this level among *current employees*, not just external market data — a new hire's offer that breaks internal equity creates a retention problem for the whole team

**Sourcing inputs**
12. **Industry/domain preference** — treated as a plus signal, not a hard filter, unless stated otherwise
13. **Location requirement** — and how strict it is (hard gate vs. soft preference) — the JD is the authority, not a project-wide default
14. **Comp range** — context for messaging tier and offer strategy, not a search filter

**Requisition logistics**
15. **Timeline** — target fill date, urgency level
16. **Budget** — recruiting spend available (agency fee, referral bonus, tooling)
17. **Backfill or net-new** — backfills inherit context (why the last person left, what worked/didn't) that net-new reqs don't have — always ask
18. **Headcount approval status** — approved, pending, or conditional — don't let sourcing outrun an unapproved req
19. **Budget owner** — who signs off on the offer, separate from the hiring manager running interviews

**Process**
20. **Hiring motion fit signals** — clues toward direct hire / contract / advisor (feeds Hiring Motion Selector)
21. **Interview process** — the company's *actual* existing loop for this function/level (stages, panel members, what each stage screens for) — don't invent a generic loop when one is already standard practice
22. **Success criteria** — what "great" looks like at 90 days, plus known failure modes from past hires (or near-hires) in this role

## Workflow

1. Accept the JD as pasted text, file, or URL, or take dictation from a hiring
   manager conversation.
2. Check whether this role has a backfill history or an internal leveling
   entry before treating anything as unknown — pull from playbooks/internal
   job architecture first, ask the hiring manager only for what's genuinely new.
3. Extract all 22 dimensions. Mark any dimension not stated as `unknown` —
   never guess and label it as fact, especially on comp/level/pay-transparency.
4. Run a compliance scan: age-proxy language, gendered phrasing, unnecessary
   degree requirements, AND the pay-transparency trigger check (dimension 10)
   — this one blocks the job ad from posting if unresolved, it isn't optional.
5. Map must-have/nice-to-have skills to evidence fields other skills can score
   against (e.g. "5+ years distributed systems" → evidence field `systems_experience_years`).
6. Output the structured object (see schema below) and a human-readable summary.
7. Flag anything materially ambiguous back to the hiring manager AND the
   budget owner (dimension 19) before sourcing starts — a req sourced against
   the wrong level or an unapproved headcount wastes real recruiter time.

## Output Schema

```json
{
  "req_id": "REQ-YYYY-MM-DD-NNN",
  "title": "...",
  "title_variants": ["...", "..."],
  "reports_to": "...",
  "team_context": "...",
  "internal_level": "...",
  "core_responsibilities": ["...", "..."],
  "must_have": [{ "signal": "...", "evidence_field": "...", "weight": 0.0 }],
  "nice_to_have": [{ "signal": "...", "evidence_field": "...", "weight": 0.0 }],
  "disqualifiers": ["..."],
  "compliance_flags": { "eeoc_terms_removed": true, "degree_required": false },
  "pay_transparency": { "required_by_location": true, "jurisdiction": "...", "resolved": false },
  "internal_pay_equity_band": { "low": 0, "high": 0, "currency": "...", "source": "current employee comp data" },
  "industry_preference": "...",
  "location": { "requirement": "...", "strict": true },
  "comp_range": "...",
  "timeline_days": 0,
  "budget": "...",
  "backfill": { "is_backfill": false, "prior_incumbent_context": "..." },
  "headcount_status": "approved | pending | conditional",
  "budget_owner": "...",
  "hiring_motion_signals": "...",
  "interview_process": ["...", "..."],
  "success_criteria_90d": "...",
  "known_failure_modes": ["..."],
  "unknowns": ["..."],
  "created_at": "ISO8601"
}
```

## Integration

Feeds into:
- **ICP Builder** — must-have/nice-to-have signals + internal_level become the scoring rubric and pay-equity check
- **Sourcing Strategy Generator** — title variants, industry, location drive channel/Boolean choice
- **Hiring Motion Selector** — timeline, budget, hiring_motion_signals
- **Job Seller** — pay_transparency block gates whether the ad/outreach can legally go out with or without a range
- **Compliance Gate** — compliance_flags checked before any outreach fires

## Files to Customize

- `playbooks/your-role-family.md` — carry forward known failure modes, success criteria, and internal level mapping per role family
- `resources/internal-job-architecture.md` — your company's actual leveling framework, kept current
