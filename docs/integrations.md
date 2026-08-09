# Integrations

Recruiting Flywheel can integrate with your existing tools.

## Slack Integration

Post hiring decisions, feedback, and predictions directly to Slack.

### Setup

```bash
# 1. Create Slack app
# 2. Get webhook URL
# 3. Add to recruiting-flywheel config

SLACK_WEBHOOK=https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXX
```

### Usage

```
Coordinator → Hiring Decision Made → Slack Notification

Message: "New hire: Sarah (Backend Engineer) 
  - Predicted success: 88%
  - Offer: $230k + 1.2%
  - Start date: [date]
  - Next: Interview feedback from Sarah's manager"
```

## Email Integration

Send hiring plans, offer letters, and feedback forms via email.

```
Coordinator → Sourcing Plan Ready → Email to Hiring Manager
  - Execution plan (day-by-day)
  - Expected timeline
  - Success probability
  - Recommended offer strategy
```

## ATS Integration (Greenhouse, Lever, Workable)

### Greenhouse Example

```json
{
  "ats": "greenhouse",
  "api_key": "YOUR_GREENHOUSE_API_KEY",
  "sync_points": [
    "candidate_added",
    "offer_sent",
    "offer_accepted",
    "hired",
    "day_30_performance",
    "day_90_performance",
    "retention_check"
  ]
}
```

**Data Sync**:
- Candidate profiles → Batch Runner for scoring
- Offer acceptance → Feedback Loop for outcome recording
- Performance reviews → Signal Hierarchy update

## GitHub Integration

Store playbooks, signal hierarchies, and outcomes in GitHub (version control).

```bash
# Auto-sync playbooks to GitHub
git add .claude/playbooks/*
git commit -m "Update playbooks from hiring outcomes"
git push
```

## Data Warehouse

Send anonymized hiring data to data warehouse for deeper analysis.

```
Hiring Decision Schema → Snowflake/BigQuery
  → Dashboard with:
    - Hiring velocity trends
    - Signal prediction accuracy
    - Channel performance ROI
    - Offer acceptance predictors
    - Hire retention cohort analysis
```

## Example: Full Workflow with Integrations

```
1. Hiring Need Identified
   → Slack: "New req opened for backend engineer"

2. Coordinator Chain Runs
   → GitHub: Playbook pulled
   → Greenhouse: Existing signal hierarchy loaded

3. Execution Plan Generated
   → Email: Hiring manager gets day-by-day plan
   → Slack: "Sourcing starting. Expect candidates by day 10"

4. Candidates Sourced
   → Batch Runner scores
   → Greenhouse: Candidates added
   → Slack: "50 qualified candidates identified"

5. Outreach Sent
   → Email variants generated
   → Slack: "Outreach live. Monitoring response rate"

6. Interviews Conducted
   → Interview Gate Predictor updates
   → Greenhouse: Interview records synced
   → Slack: "Candidate A: 85% pass probability"

7. Offer Made
   → Offer Dynamics Calculator used
   → Greenhouse: Offer created and sent
   → Email: Offer letter to candidate
   → Slack: "Offer sent. Expected response: 78%"

8. Outcome Recorded
   → Feedback Loop triggered
   → Signal Hierarchy updated
   → Playbook refined
   → GitHub: Playbook committed
   → Data warehouse: Anonymized outcome stored
   → Slack: "Hire successful. Next role in this family will be 10% faster"
```

## Privacy & Compliance

All integrations anonymize candidate data:
- No candidate names in predictions (signals reference only background/skills)
- No salary data stored (only ranges)
- Compliance with GDPR, CCPA, local privacy laws
- Audit logs for all data access
