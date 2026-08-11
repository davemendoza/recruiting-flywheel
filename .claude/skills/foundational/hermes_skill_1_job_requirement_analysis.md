# Job Requirement Analysis

Extract signal from job descriptions into 18-dimension structured analysis. This feeds directly into the Hermes orchestrator for downstream enrichment, scoring, and Signal Hierarchy learning.

## Workflow

**INPUT:** Job description (pasted, URL, or file)

**OUTPUT:** Structured 18-dimension analysis that persists for reuse across all 12 skills

**PROCESS:**
1. Parse role title, level, function, reporting structure
2. Extract explicit requirements (years, certs, languages, tools)
3. Identify implicit signals (team stage, problem domain, technical depth, autonomy level)
4. Map to skill taxonomy with hierarchy weights
5. Flag credential inflation (asking for 10 years when 5 exists in market)
6. Identify market context (startup vs scale-up vs enterprise hiring pattern)
7. Assess hiring urgency and timeline (signals from language and role criticality)
8. Generate JSON output that caches for orchestrator reuse

## Integration Points

- **Orchestrator:** This analysis is cached (reused across all 12 skills, 75% token savings)
- **ICP Builder:** Uses this analysis as rubric foundation
- **Sourcing Strategy:** Uses skill taxonomy to guide search
- **Signal Hierarchy:** Learns which dimensions correlate with actual hires
- **Market Intelligence Scout:** Uses role level/function for comparable analysis

## Triggers

- "Analyze this JD"
- "Parse job requirements"
- "Extract signal from this description"
- "Job requirement analysis for [role]"

## Output (Cached JSON)

```json
{
  "role_title": "...",
  "role_level": "IC3/IC4/Manager/Senior/Staff",
  "role_family": "...",
  "years_required": N,
  "hard_requirements": [...],
  "soft_requirements": [...],
  "skill_taxonomy": {
    "infrastructure": { "weight": 0.8, "specific": [...] },
    "data": { "weight": 0.4, "specific": [...] },
    "security": { "weight": 0.3, "specific": [...] }
  },
  "credential_inflation_flags": [...],
  "market_position": "startup/scale/enterprise",
  "urgency_signals": "high/medium/low",
  "hiring_timeline_days": N,
  "location_flexibility": "remote/hybrid/onsite",
  "competitive_context": "..."
}
```

## Cost Model

- Single call per role (cached, reused by all downstream skills)
- ~2-3k tokens per analysis
- Orchestrator caches for 90 days (repeating roles = $0 cost)

## Failure Modes & Learning

- Misweighting requirements (what actually predicted hires vs what JD emphasized)
- Ignoring credential inflation that creates rejection friction
- Over-interpreting urgency signals

Track: After each hire, compare JD prediction to actual hire profile. Signal Hierarchy learns which dimensions mattered.

## Integration with Feedback Loop

Hiring Manager Feedback Loop captures: "We hired despite asking for X, we rejected despite having Y." This updates weight on future Job Requirement Analysis for this role family.
