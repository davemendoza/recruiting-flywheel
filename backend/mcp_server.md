# Recruiting Flywheel MCP Server

Custom Model Context Protocol (MCP) server for recruiting intelligence context and data management.

## Overview

This MCP server provides Claude with access to:
- Hiring decision history
- Signal hierarchies (learned predictive signals)
- Playbooks (role-family specific strategies)
- Market intelligence data
- Candidate scoring and ranking
- Feedback loop data

## Tools Exposed

### 1. `get_signal_hierarchy`
**Purpose**: Retrieve learned signals for a role family
**Input**: 
```json
{ "role_family": "backend-engineer" }
```
**Output**: Signal hierarchy with predictive signals, weak signals, risk signals

### 2. `record_hiring_decision`
**Purpose**: Log a hiring decision (offer accepted/rejected)
**Input**:
```json
{
  "candidate_name": "Sarah",
  "role_family": "backend-engineer",
  "decision": "hire|reject",
  "reason": "Technical depth + infrastructure experience",
  "signals_present": ["rust", "infrastructure", "stripe_background"],
  "prediction_accuracy": "high|medium|low"
}
```
**Output**: Decision recorded, signal hierarchy updated

### 3. `get_playbook`
**Purpose**: Retrieve strategies that worked for a role family
**Input**: 
```json
{ "role_family": "product-manager" }
```
**Output**: Playbook with best channels, outreach tone, interview gates, offer strategy

### 4. `update_playbook`
**Purpose**: Save new learnings from hiring cycle
**Input**:
```json
{
  "role_family": "product-manager",
  "what_worked": ["LinkedIn outreach", "Referral bonus"],
  "what_didnt": ["Cold email"],
  "signals_to_prioritize": ["shipping_velocity", "user_empathy"],
  "offers_accepted": 3,
  "offers_rejected": 1
}
```
**Output**: Playbook updated, next role in family will use this

### 5. `predict_interview_outcomes`
**Purpose**: Predict interview gate pass rates for a candidate
**Input**:
```json
{
  "candidate_background": {...},
  "role_family": "backend-engineer",
  "interview_gates": ["phone_screen", "technical", "culture_fit"]
}
```
**Output**: Pass rate predictions for each gate + suggested validation questions

### 6. `score_candidate`
**Purpose**: Score candidate against signal hierarchy
**Input**:
```json
{
  "candidate": {...},
  "role_family": "backend-engineer"
}
```
**Output**: Signal scores, predicted success rate, risk flags

### 7. `get_market_intelligence`
**Purpose**: Get current market conditions for a role
**Input**:
```json
{ "role_title": "Backend Engineer", "location": "SF", "seniority": "senior" }
```
**Output**: Market heat, salary ranges, competitor hiring, fill time predictions

### 8. `generate_feedback_form`
**Purpose**: Generate feedback questionnaire after hiring decision
**Input**:
```json
{
  "candidate_name": "Sarah",
  "role_family": "backend-engineer",
  "stage": "offer_decision" | "day_30" | "day_90" | "day_365"
}
```
**Output**: Structured form with questions to capture learnings

### 9. `batch_score_candidates`
**Purpose**: Score multiple candidates, return ranked list
**Input**:
```json
{
  "candidates": [...],
  "role_family": "backend-engineer",
  "top_n": 30
}
```
**Output**: Ranked candidate list with scores, top risks, suggested outreach sequence

### 10. `get_hiring_metrics`
**Purpose**: Get hiring velocity, quality, cost-per-hire metrics
**Input**:
```json
{ "role_family": "backend-engineer", "time_period": "last_90_days" }
```
**Output**: Time-to-fill, offer acceptance rate, hire quality, cost-per-hire, trends

## Installation (For Self-Hosted)

```bash
# Install dependencies
pip install mcp-server flask

# Start MCP server
python backend/mcp_server.py --port 3001
```

## Connection in Claude

```
{
  "name": "recruiting-flywheel-mcp",
  "type": "stdio",
  "command": "python",
  "args": ["backend/mcp_server.py"]
}
```

## Data Flow

```
Claude Skill
    ↓
MCP Server Request (e.g., score_candidate)
    ↓
MCP Server Process (load signal hierarchy, score)
    ↓
MCP Server Response (scores + predictions)
    ↓
Claude Skill Receives Data
    ↓
Claude Generates Output
```

## Authentication

For cloud deployment, use:
- API key authentication (bearer token)
- OAuth 2.0 for team access
- Row-level security (each team's data isolated)

## Privacy & Security

- No candidate PII in signals (signals reference only background/skills)
- Feedback loop data anonymized (no candidate names in predictive models)
- Team-level data isolation
- Audit logs for all data access
