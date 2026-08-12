---
name: layer-1-foundation/candidate-icp-builder
description: >
  Turn a Job Requirement Analysis into a weighted candidate scoring rubric (an
  Ideal Candidate Profile). Converts qualitative must-haves into a rubric that
  Autonomous Batch Runner and Signal Hierarchy Builder can score candidates
  against consistently. Trigger on: "build a scoring rubric", "what does a great
  candidate look like for this role", "score candidates against this JD", or
  right after Job Requirement Analysis completes for a new req.
tools: Read, Write
user_invocable: true
---

# ICP Builder (Ideal Candidate Profile)

**Purpose**: Turn a JD's must-haves/nice-to-haves into a weighted, consistently
scoreable rubric — the difference between "communication, systems thinking, 5+
years" (unscoreable) and a rubric every candidate can be scored against the same way.

**When to use**: Immediately after Job Requirement Analysis, before any sourcing starts.

## Workflow

1. Read the Job Requirement Analysis output (must_have, nice_to_have, disqualifiers).
2. For each must-have signal, define what *evidence* would confirm it (a title,
   a GitHub repo, a specific technology, a metric in a past role) — not an adjective.
3. Assign weights: must-haves default to gating (0 = disqualified), nice-to-haves
   are additive (0.0-1.0 contribution to composite score).
4. If Signal Hierarchy Builder has learned weights for this role family already,
   blend them in — don't start from a fully generic rubric if history exists.
5. Define score bands: what composite score = Tier 1 (fast-track), STRONG
   (qualify), HM_SCREEN (borderline, human review), PASS (reject).
6. Output the rubric + a worked example scoring a hypothetical candidate.

## Example

```
ROLE: Staff ML Engineer, Ranking

MUST-HAVE (gating):
- PyTorch or JAX in production → evidence: frameworks field, weight: gate
- 2+ years distributed training → evidence: role history, weight: gate

SCORED (0.0-1.0 each, composite = weighted sum):
- ML publications (0.25) → evidence: papers field, count + venue quality
- Open-source ML contribution (0.20) → evidence: github_repos, stars/adoption
- Ranking/recsys domain experience (0.30) → evidence: role history text match
- Shipped to production at scale (0.25) → evidence: role history + metrics mentioned

SCORE BANDS:
- TIER_1: composite >= 0.85
- STRONG: composite >= 0.65
- HM_SCREEN: composite >= 0.45
- PASS: composite < 0.45
```

## Integration

Receives from:
- **Job Requirement Analysis** — must_have/nice_to_have signals
- **Signal Hierarchy Builder** — learned weights from past hires in this role family (use if available)

Feeds into:
- **Autonomous Batch Runner** — the rubric it scores candidates against
- **Sourcing Strategy Generator** — which signals are worth building Boolean strings around

## Files to Customize

- `playbooks/your-role-family.md` — save the rubric that actually predicted hires, reuse next time
