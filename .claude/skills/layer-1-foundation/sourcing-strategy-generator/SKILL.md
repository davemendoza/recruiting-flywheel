---
name: layer-1-foundation/sourcing-strategy-generator
description: >
  Generate the sourcing plan for a role — Boolean strings, X-ray patterns,
  channel sequence — built for in-house TA: mandatory internal-pipeline-first
  gate (mine your own ATS/past candidates before external search), internal
  mobility check, and cross-req dedup so candidates aren't messaged for
  competing internal roles. Trigger on: "where do I find these candidates",
  "build a sourcing strategy", "give me Boolean strings for this role", or
  right after ICP Builder, before any search execution begins.
tools: Read, Write
user_invocable: true
---

# Sourcing Strategy Generator

**Purpose**: Turn a requirement + rubric into an executable sourcing plan.
This is the last Layer 1 step before search execution (LinkedIn Recruiter,
GitHub, X-ray, etc.) starts.

**Why this differs from agency-style sourcing plans**: An agency has no
internal pipeline to check — every search starts external, every candidate
is new to them. In-house TA almost never starts from zero: there's an ATS
full of past applicants and pipeline candidates, an internal mobility policy
that may require the role be posted internally first, and other open reqs
that might already be talking to the same people. Skipping straight to
external Boolean search wastes real time and burns candidate goodwill
(nobody wants two recruiters from the same company messaging them for
different roles in the same week).

**When to use**: After ICP Builder produces the scoring rubric, before any
external search is run.

## Workflow

**Step 0 — Internal-pipeline-first gate (mandatory, not optional)**

1. Mine your own ATS/CRM against the ICP rubric before touching an external
   channel. This project's own data point: roughly 46% of hires come from
   past pipeline — treat this as the highest-ROI, lowest-cost step, not a
   nice-to-have. Score every past applicant/pipeline candidate against the
   current rubric; anyone above the STRONG threshold gets flagged before any
   external search begins.
2. **Internal mobility check**: does company policy require this role be
   posted internally, or a minimum internal-posting window, before external
   sourcing starts? If yes, this isn't a step to route around — respect it
   and note the earliest date external search can legally/procedurally begin.
3. **Cross-req dedup check**: query other currently-open reqs' candidate
   lists. If someone strong for this role is already in active conversation
   for a different req, flag it to both recruiters rather than starting a
   second, uncoordinated outreach thread with the same person.

**Step 1 — External sourcing plan (only after Step 0 is complete)**

4. Identify the highest-signal title/phrase pattern — the structural way a
   real practitioner in this exact role would describe themselves (pairs
   with `linkedin-recruiter-autosearch` if installed, for the full "X to the
   Y" pattern technique and known LinkedIn Recruiter UI failure modes).
5. Build feeder-company/pedigree lists from must-have signals.
6. Identify false-positive patterns to exclude — the single most common
   wrong match for this role/title combination.
7. Generate per-channel search strings:
   - **LinkedIn/Recruiter**: Boolean title + company + keyword combinations
   - **GitHub**: X-ray patterns for repo/language/org signals
   - **General web**: X-ray operators (`site:`, `intitle:`) for personal
     sites, conference speaker pages, niche community forums
8. Sequence channels by expected yield vs. effort (cheapest/highest-signal first).
9. Output the full plan: Step 0 results first, then channels in order,
   search strings per channel, feeder list, exclusion list.

## Example

```
STEP 0 — INTERNAL PIPELINE FIRST:
- ATS scan: 340 past candidates for this role family. 4 score STRONG or
  above against the current rubric, 0 previously rejected for a reason that
  still applies. Flagged for outreach before external search.
- Internal mobility check: policy requires 5 business days internal posting
  before external sourcing. Posted internally on [date]; external search
  cleared to start [date + 5 business days].
- Cross-req dedup: 1 candidate in the flagged-4 is already in active
  conversation for a different open req (Staff Backend Eng). Flagged to
  both recruiters — single point of contact assigned to avoid duplicate outreach.

STEP 1 — EXTERNAL PLAN (starts after internal posting window clears):

STRUCTURAL PATTERN: "Staff ML Engineer" OR "Principal ML Engineer" combined
with ranking/recsys keywords — title alone under-constrains.

FEEDER COMPANIES: [companies known for large-scale ranking/recsys systems]
EXCLUDE: candidates whose only "ranking" signal is SEO/marketing ranking (false positive)

CHANNEL SEQUENCE:
1. LinkedIn Recruiter — Boolean: title OR-set + Keywords gate + feeder companies as Can-have
2. GitHub X-ray — recommendation-system, ranking, learning-to-rank repo topics + location filter
3. Web X-ray — site:*.github.io OR site:*.dev "ranking" "recommendation system"
```

## Integration

Receives from:
- **Job Requirement Analysis** — title variants, location, industry, backfill status
- **ICP Builder** — must-have/nice-to-have signals to score internal pipeline and build external search terms/feeder lists

Feeds into:
- **Autonomous Batch Runner** — the search strings and channel sequence it executes
- **Hiring Motion Selector** — expected yield/effort per channel informs motion choice
- **Sourcing Strategy Optimizer** (Layer 4) — this run's actual results become input to future channel prioritization

## Files to Customize

- `playbooks/your-role-family.md` — save which search patterns and feeder lists actually converted
- `resources/internal-mobility-policy.md` — your company's actual internal-posting requirement, so Step 0 checks something real
- `resources/channel-performance-guide.md` — track response rate by channel over time
