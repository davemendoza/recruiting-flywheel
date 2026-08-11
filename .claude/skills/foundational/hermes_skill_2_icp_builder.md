# Candidate ICP Builder

Convert Job Requirement Analysis into weighted scoring rubric with tier definitions (Strong Yes, Yes, Maybe, No). This rubric anchors all downstream scoring and feeds directly into Signal Hierarchy learning.

## Workflow

**INPUT:** Cached Job Requirement Analysis + hiring constraints (timeline, budget, level)

**OUTPUT:** Weighted ICP rubric that persists and learns from Feedback Loop

**PROCESS:**
1. Take 18-dimension analysis from Job Requirement Analysis
2. Identify must-have threshold (without this, candidate is No regardless of other signals)
3. Weight requirements by predictive power (not just JD emphasis)
4. Define tier thresholds: Strong Yes (90%+ hire probability), Yes (70%+), Maybe (50%+), No
5. Create scoring checklist with specific evidence requirements
6. Flag red flags (disqualifiers)
7. Output rubric that interacts with Signal Hierarchy weights

## Integration Points

- **Orchestrator:** Rubric cached, reused across batch runs (no re-computation)
- **Signal Hierarchy Builder:** Learns which rubric dimensions actually predict hires
- **Autonomous Batch Runner:** Applies this rubric + Signal Hierarchy weights to score candidates
- **Feedback Loop:** Updates tier thresholds based on hire outcomes

## Triggers

- "Build scoring rubric for this role"
- "Create ICP from this job analysis"
- "What's a Strong Yes for [role]?"
- "Generate evaluation tiers"

## Output (Cached, Learnable)

```json
{
  "role": "...",
  "must_haves": [
    { "criterion": "Shipped production code", "weight": 1.0, "evidence": "GitHub/CV proof" }
  ],
  "strong_yes_criteria": [
    { "criterion": "Worked at [Company]", "weight": 0.8, "evidence": "LinkedIn/experience" }
  ],
  "tier_definitions": {
    "strong_yes": "Must-haves + 2+ Strong Yes criteria",
    "yes": "Must-haves + 1 Strong Yes criterion",
    "maybe": "Must-haves only",
    "no": "Missing must-have"
  },
  "red_flags": [...],
  "scoring_checklist": [...]
}
```

## Cost Model

- Computed once per role, cached for 90 days
- ~1-2k tokens
- Reused by Autonomous Batch Runner (no per-candidate cost)

## Learning Integration

Signal Hierarchy Builder updates weights after every 5-10 hires. If rubric says "Strong Yes" but candidate was rejected, learn why. If rubric says "No" but candidate was hired, recalibrate must-haves.

## Feedback Loop

"We hired this candidate despite tier being Maybe" → Signal Hierarchy recalibrates tier thresholds for next role in this family.
