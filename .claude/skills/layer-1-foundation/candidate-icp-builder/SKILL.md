---
name: layer-1-foundation/candidate-icp-builder
description: >
  Turn a Job Requirement Analysis into a weighted, panel-calibrated candidate
  scoring rubric (Ideal Candidate Profile — evaluating candidates against a
  req, not a sales "Ideal Customer Profile"). Built for in-house TA: pulls
  from Signal Hierarchy on day one instead of starting cold, and checks the
  rubric against internal pay equity, not just skills. Trigger on: "build a
  scoring rubric", "what does a great candidate look like for this role",
  "score candidates against this JD", or right after Job Requirement Analysis.
tools: Read, Write
user_invocable: true
---

# Ideal Candidate Profile (ICP) Builder

**Note on naming**: "ICP" here means **Ideal Candidate Profile** — a scoring
rubric for evaluating candidates against a specific requisition. It is not
the sales/agency term "Ideal Customer Profile." If your workflow doesn't
involve scoring inbound or sourced candidates against a rubric, this skill
isn't relevant to you.

**Purpose**: Turn a JD's must-haves/nice-to-haves into a weighted, consistently
scoreable rubric that a full interview panel can use the same way — the
difference between "communication, systems thinking, 5+ years" (unscoreable,
and different for every interviewer) and a rubric everyone scores identically.

**Why this differs from agency-style rubric building**: An agency builds a
fresh rubric per client, per req, usually from one recruiter's judgment. In-house
TA has something an agency doesn't: your own hiring history. A rubric built
cold every time throws that away. This version starts from what your Signal
Hierarchy has already learned, and is built to be calibrated across a panel,
not just used by one recruiter.

**When to use**: Immediately after Job Requirement Analysis, before any
sourcing or interview scheduling starts.

## Workflow

1. Read the Job Requirement Analysis output (must_have, nice_to_have,
   disqualifiers, internal_level, internal_pay_equity_band).
2. **Check Signal Hierarchy Builder first.** If this role family has 5+ prior
   hiring decisions logged, pull the learned weights — don't build a rubric
   from scratch when data already exists. Blend learned weights with the
   JD's stated must-haves; flag any conflict between them explicitly (e.g.
   "JD says degree required, but Signal Hierarchy shows zero correlation
   with your actual hires — worth revisiting with the hiring manager").
3. For each must-have signal, define what *evidence* would confirm it (a
   title, a repo, a specific technology, a metric in a past role) — not an
   adjective.
4. Assign weights: must-haves default to gating (0 = disqualified),
   nice-to-haves are additive (0.0-1.0 contribution to composite score).
5. Define score bands: what composite score = Tier 1 (fast-track), STRONG
   (qualify), HM_SCREEN (borderline, human review), PASS (reject).
6. **Panel calibration pass**: if more than one person will interview against
   this rubric, walk each interviewer through 2-3 sample profiles and confirm
   they'd score them the same way. A rubric only one person understands isn't
   a rubric, it's that person's opinion with extra steps.
7. **Pay equity check**: confirm the score bands don't implicitly encode a
   comp expectation that conflicts with internal_pay_equity_band from Job
   Requirement Analysis (e.g. don't let "Tier 1" quietly mean "will accept
   below-band comp because they're passive/underpaid elsewhere").
8. Output the rubric, the panel calibration notes, and a worked example
   scoring a hypothetical candidate.

## Example

```
ROLE: Staff ML Engineer, Ranking (Internal Level: IC5)

SIGNAL HIERARCHY CHECK: 8 prior hires in this family. Learned weights show
"shipped to production at scale" (91% success) outweighs publication count
(no significant correlation) — JD draft over-weighted publications, flagged
back to hiring manager.

MUST-HAVE (gating):
- PyTorch or JAX in production → evidence: frameworks field, weight: gate
- 2+ years distributed training → evidence: role history, weight: gate

SCORED (0.0-1.0 each, composite = weighted sum):
- Shipped ranking/recsys to production at scale (0.40) → evidence: role
  history + metrics mentioned [learned weight, not JD's original guess]
- Open-source ML contribution (0.20) → evidence: github_repos, stars/adoption
- Ranking/recsys domain experience (0.25) → evidence: role history text match
- ML publications (0.15) → evidence: papers field [downweighted per Signal Hierarchy]

SCORE BANDS:
- TIER_1: composite >= 0.85
- STRONG: composite >= 0.65
- HM_SCREEN: composite >= 0.45
- PASS: composite < 0.45

PANEL CALIBRATION: 3 interviewers scored the same 2 sample profiles.
Interviewer B initially over-weighted publication count relative to the
rubric — corrected before live interviews started.

PAY EQUITY CHECK: internal_pay_equity_band for IC5 is $210-260k. Rubric does
not encode any assumption about candidate comp expectations — confirmed clean.
```

## Integration

Receives from:
- **Job Requirement Analysis** — must_have/nice_to_have signals, internal_level, internal_pay_equity_band
- **Signal Hierarchy Builder** — learned weights from past hires in this role family (check first, always)

Feeds into:
- **Autonomous Batch Runner** — the rubric it scores candidates against
- **Sourcing Strategy Generator** — which signals are worth building Boolean strings around
- **Interview Gate Predictor** — rubric weak points become pre-screening questions

## Files to Customize

- `playbooks/your-role-family.md` — save the rubric that actually predicted hires, reuse next time
- `resources/panel-calibration-log.md` — track which interviewers needed correction and on what dimension, over time
