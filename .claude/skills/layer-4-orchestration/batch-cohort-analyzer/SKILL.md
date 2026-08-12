---
name: layer-4-orchestration/batch-cohort-analyzer
description: >
  Identify patterns across all sourced candidates — which universities,
  companies, titles, or channels over-index in your actual hires. Trigger on:
  "analyze patterns across our hires", "which channels actually convert", or
  after hiring multiple people, to discover what actually works at your company.
tools: Read, Write
user_invocable: true
---

# Batch Cohort Analyzer

**Purpose**: Identify patterns across all sourced candidates to inform future sourcing strategy.

**When to use**: After hiring multiple people, to discover what actually works at your company.

## What It Does

Analyzes all sourced + hired candidates across multiple roles:

1. **Company overrepresentation** — "70% of our hires came from Stripe/Vercel/Anthropic"
2. **Title patterns** — "We hire from Y roles into X, but never from Z"
3. **Education patterns** — "70% from Stanford/MIT/CMU, but one great hire from state school"
4. **Experience patterns** — "All our successful founding engineers had 3-5 years scale-up experience"
5. **Geographic patterns** — "SF area: 92% success, NYC: 60%, others: varies"
6. **Skill patterns** — "Infrastructure knowledge > language expertise, contrary to job posting"
7. **Channel performance** — "LinkedIn: 12% conversion, Referral: 45% conversion, Recruiter: 35%"

## Example

**Across 15 backend engineer hires**:
- **Company pattern**: 80% from Stripe/Vercel/Anthropic (competitors' former employees)
- **Experience pattern**: All had "shipped at scale" (not just "experienced")
- **Education**: 85% top schools, but 1 Stanford dropout great hire (suggests prestige is weak signal)
- **Channel success**: Referral 95%, Direct outreach (to these companies) 70%, Cold outreach 20%, Recruiter 50%
- **Geography**: SF 95% success, East Coast 60%, Remote 40%

**Recommendation**: "For next backend hire: prioritize ex-Stripe/Vercel with shipping experience from SF or willing to relocate. Use referral bonus first, then targeted outreach to these companies. Cold outreach not worth effort."

## Integration

Receives data from:
- **Hiring Manager Feedback Loop** — Hire outcomes across all roles
- **Autonomous Batch Runner** — Sourced candidate data
- **All past hires** — Background, company, education, geography

Feeds into:
- **Signal Hierarchy Builder** — "These company sources predict success"
- **Sourcing Strategy Generator** — "Prioritize these channels/companies"
- **Hiring Motion Selector** — "For this role, this motion works best"
- **Market Intelligence Scout** — "Market is shifting, adjust strategy"
