---
name: layer-1-foundation/sourcing-strategy-generator
description: >
  Generate the concrete sourcing plan for a role — Boolean search strings,
  X-ray search patterns, target channels, and feeder-company/pedigree lists —
  from a Job Requirement Analysis and ICP. Trigger on: "where do I find these
  candidates", "build a sourcing strategy", "give me Boolean strings for this
  role", or right after ICP Builder, before any search execution begins.
tools: Read, Write
user_invocable: true
---

# Sourcing Strategy Generator

**Purpose**: Turn a requirement + rubric into an executable sourcing plan —
which channels to use, in what order, and the exact search strings to run on
each. This is the last Layer 1 step before search execution (LinkedIn
Recruiter, GitHub, X-ray, etc.) actually starts.

**When to use**: After ICP Builder produces the scoring rubric, before any
search is run.

## Workflow

1. Read the Job Requirement Analysis (title variants, location, industry
   preference) and ICP (must-have/nice-to-have signals).
2. Identify the highest-signal title/phrase pattern — the structural way a
   real practitioner in this exact role would describe themselves (see
   `linkedin-recruiter-autosearch` skill for the full "X to the Y" pattern
   technique if this project has it installed).
3. Build feeder-company / pedigree lists from must-have signals (e.g. specific
   companies known for the tech stack or domain in question).
4. Identify false-positive patterns to exclude (the single most common wrong
   match for this role/title combination).
5. Generate per-channel search strings:
   - **LinkedIn/Recruiter**: Boolean title + company + keyword combinations
   - **GitHub**: X-ray patterns for repo/language/org signals
   - **General web**: X-ray search operators (`site:`, `intitle:`, etc.) for
     personal sites, conference speaker pages, or niche community forums
6. Sequence channels by expected yield vs. effort (cheapest/highest-signal first).
7. Output the full plan: channels in order, search strings per channel,
   feeder list, exclusion list.

## Example

```
ROLE: Staff ML Engineer, Ranking (from ICP: PyTorch/JAX gate, ranking domain scored)

STRUCTURAL PATTERN: "Staff ML Engineer" OR "Principal ML Engineer" combined
with ranking/recsys keywords — title alone under-constrains (see Known UI
failure modes in linkedin-recruiter-autosearch: title-only filters can fail
to gate at all).

FEEDER COMPANIES: [companies known for large-scale ranking/recsys systems]
EXCLUDE: candidates whose only "ranking" signal is SEO/marketing ranking (false positive)

CHANNEL SEQUENCE:
1. LinkedIn Recruiter — Boolean: title OR-set + Keywords gate (ranking, recsys,
   candidate generation) + feeder companies as Can-have
2. GitHub X-ray — recommendation-system, ranking, learning-to-rank repo topics
   combined with location filter
3. Web X-ray — site:*.github.io OR site:*.dev "ranking" "recommendation system"
   for personal sites/blogs signaling deep expertise
```

## Integration

Receives from:
- **Job Requirement Analysis** — title variants, location, industry
- **ICP Builder** — must-have/nice-to-have signals to build search terms and feeder lists from

Feeds into:
- **Autonomous Batch Runner** — the search strings and channel sequence it executes
- **Hiring Motion Selector** — expected yield/effort per channel informs motion choice
- **Sourcing Strategy Optimizer** (Layer 4) — this run's actual results become input to future channel prioritization

## Files to Customize

- `playbooks/your-role-family.md` — save which search patterns and feeder lists actually converted
- `resources/channel-performance-guide.md` — track response rate by channel over time
