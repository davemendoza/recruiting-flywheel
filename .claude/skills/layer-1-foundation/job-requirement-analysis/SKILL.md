---
name: layer-1-foundation/job-requirement-analysis
description: >
  18-dimension structured breakdown of a job requirement — the entry point of the
  Recruiting Flywheel. Turns a JD (pasted text, file, or URL) or a hiring manager's
  informal description into a structured requirement object that ICP Builder,
  Sourcing Strategy Generator, and every downstream Layer 2-4 skill consumes.
  Trigger on: "analyze this job requirement", "break down this JD", "what am I
  actually hiring for", or when a JD/role description is shared and no structured
  analysis exists yet for it.
tools: Read, Write
user_invocable: true
---

# Job Requirement Analysis

**Purpose**: Convert a job description or informal role brief into a structured,
18-dimension requirement object. Nothing downstream in the Flywheel should run
against a raw JD — it should run against this analysis.

**When to use**: First step for any new role. Re-run when a hiring manager
materially changes scope (level, must-haves, comp) mid-search.

## The 18 Dimensions

1. **Title(s)** — this company's title + how other companies would title the same function
2. **Reports to** — role and seniority of the manager
3. **Team / org context** — team size, function, where it sits in the org
4. **Seniority band** — years of experience, IC vs. lead vs. manager
5. **Core responsibilities** — the 3-5 things this person is actually accountable for
6. **Must-have skills** — hard requirements, evidence-mappable (not vibes)
7. **Nice-to-have skills** — plus signals, never gating
8. **Disqualifiers** — explicit reasons to reject (stated by hiring manager, not inferred)
9. **Compliance flags** — protected-class language, age-proxy phrasing, degree requirements to scrub
10. **Industry/domain preference** — treated as a plus signal, not a hard filter, unless stated otherwise
11. **Location requirement** — and how strict it is (hard gate vs. soft preference) — the JD is the authority, not a project-wide default
12. **Comp range** — context for messaging tier and offer strategy, not a search filter
13. **Timeline** — target fill date, urgency level
14. **Budget** — recruiting spend available (recruiter fee, referral bonus, tooling)
15. **Hiring motion fit signals** — clues toward direct hire / contract / advisor (feeds Hiring Motion Selector)
16. **Interview process** — stages, who's involved, what each stage actually screens for
17. **Success criteria** — what "great" looks like at 90 days
18. **Failure modes** — what past hires (or near-hires) in this role got wrong

## Workflow

1. Accept the JD as pasted text, file, or URL, or take dictation from a hiring
   manager conversation.
2. Extract all 18 dimensions. Mark any dimension not stated as `unknown` — never
   guess and label it as fact.
3. Run a compliance scan: flag age-proxy language ("recent grad", "digital
   native"), gendered phrasing, degree requirements not actually required.
4. Map must-have/nice-to-have skills to evidence fields other skills can score
   against (e.g. "5+ years distributed systems" → evidence field `systems_experience_years`).
5. Output the structured object (see schema below) and a human-readable summary.
6. Flag anything materially ambiguous back to the hiring manager before sourcing starts.

## Output Schema

```json
{
  "req_id": "REQ-YYYY-MM-DD-NNN",
  "title": "...",
  "title_variants": ["...", "..."],
  "reports_to": "...",
  "team_context": "...",
  "seniority_band": "...",
  "core_responsibilities": ["...", "..."],
  "must_have": [{ "signal": "...", "evidence_field": "...", "weight": 0.0 }],
  "nice_to_have": [{ "signal": "...", "evidence_field": "...", "weight": 0.0 }],
  "disqualifiers": ["..."],
  "compliance_flags": { "eeoc_terms_removed": true, "degree_required": false },
  "industry_preference": "...",
  "location": { "requirement": "...", "strict": true },
  "comp_range": "...",
  "timeline_days": 0,
  "budget": "...",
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
- **ICP Builder** — must-have/nice-to-have signals become the scoring rubric
- **Sourcing Strategy Generator** — title variants, industry, location drive channel/Boolean choice
- **Hiring Motion Selector** — timeline, budget, hiring_motion_signals
- **Compliance Gate** — compliance_flags checked before any outreach fires

## Files to Customize

- `playbooks/your-role-family.md` — carry forward known failure modes and success criteria per role family
