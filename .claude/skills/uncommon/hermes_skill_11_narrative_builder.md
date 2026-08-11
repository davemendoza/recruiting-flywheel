# Candidate Narrative Builder

Tell the story interviewers need beyond the rubric. Extract trajectory, fit hypothesis, differentiators, risk profile, validation questions, talking points.

## Workflow

**INPUT:** Candidate profile + rubric score + role context

**OUTPUT:** One-page candidate brief (trajectory, fit, risks, validation questions, talking points)

**PROCESS:**
1. Extract career trajectory (pattern: startup → scale-up → leadership? Or: deep specialist?)
2. Identify fit hypothesis (why we think they succeed for this role)
3. Highlight differentiators (shipped X, built Y at Z company, led A across B, side project C)
4. Surface risk profile (gaps, transitions, unknowns)
5. Generate validation questions for interviewers (confirm fit hypothesis)
6. Create talking points (for hiring manager to reference in conversation)
7. Flag surprising elements (unexpected strength or gap to probe)

## Integration Points

- **Hiring Manager Feedback Loop:** Brief informs questions hiring manager asks, which feeds back into learning

## Output

```markdown
# [Candidate Name] - [Role] Brief

## Trajectory
[Career story & pattern]

## Fit Hypothesis
[Why they're strong for this role]

## Differentiators
- [Strength 1 with proof]
- [Strength 2 with proof]

## Risk Profile
- [Risk 1: impact if real]
- [Risk 2: impact if real]

## Validation Questions
- [Question 1]
- [Question 2]

## Talking Points
- [Point 1]
- [Point 2]
```

## Cost Model

- ~1-2k tokens per candidate

## Learning

After hire decision: Was narrative accurate? Did validation questions predict success? Update narrative framework after every 10 hires.
