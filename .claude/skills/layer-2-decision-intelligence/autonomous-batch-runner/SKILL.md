---
name: layer-2-decision-intelligence/autonomous-batch-runner
description: >
  Run an unsupervised sourcing cycle end to end: search, enrich, score, rank,
  and flag top candidates without manual handoff between steps. Trigger on:
  "run a batch sourcing pass", "score these candidates", "chain search and
  scoring together", or when you have a sourcing volume too large to review manually.
tools: Read, Write, Bash
user_invocable: true
---

# Autonomous Batch Runner

**Purpose**: Run unsupervised sourcing cycle: search → enrich → score → rank → flag.

**When to use**: When you have time and want to let Claude handle the volume sourcing.

## What It Does

Takes your search strategy and runs the full pipeline without manual handoff:

1. **Search** — Execute Boolean searches from Sourcing Strategy Generator
2. **Enrich** — Gather candidate data (background, skills, signals)
3. **Score** — Score each candidate against Signal Hierarchy
4. **Rank** — Rank all candidates by predicted success
5. **Flag** — Highlight top 30, identify outliers, suggest outreach sequence

**Output**: Ranked candidate list ready for Channel Variant Generator outreach.

## How to Use It

**You say**: "Run batch sourcing for backend engineers. Search Strategy: [Rust engineers from Vercel/Cloudflare/Stripe]. Signal Hierarchy: [your signals]. Give me top 30."

**Autonomous Batch Runner**:
- Executes searches (LinkedIn, GitHub, etc.)
- Scores each of 500+ candidates
- Ranks by likelihood to hire
- Returns: Top 30 with scores, top 5 with narratives, outliers to watch

**Time saved**: What takes 40 hours of manual screening, takes Claude 30 minutes.

## The System

```
INPUT: Search Strategy + Signal Hierarchy
  ↓
SEARCH → Find candidates matching criteria
  ↓
ENRICH → Gather data on each (background, skills, GitHub, etc.)
  ↓
SCORE → Apply Signal Hierarchy to each candidate
  ↓
RANK → Sort by predicted success rate
  ↓
FLAG → Identify top tier + outliers + watch-outs
  ↓
OUTPUT: Ranked list ready for outreach
```

## Integration

Requires inputs from:
- **Sourcing Strategy Generator** — What to search for
- **Signal Hierarchy Builder** — How to score

Produces output for:
- **Channel-Specific Variant Generator** — Here's who to reach out to
- **Candidate Narrative Builder** — Build narratives for top 30
- **Interview Gate Predictor** — Prepare for these candidates

## Customization

- Adjust scoring weights in Signal Hierarchy
- Add exclusion criteria (competitors, geographic)
- Set top N threshold (want top 10? top 50?)
