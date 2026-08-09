# Autonomous Coordinator

Meta-skill that orchestrates all 12 skills into coherent hiring workflows.

## Purpose

Instead of calling skills individually, Autonomous Coordinator:
1. Understands your context (role, timeline, constraints)
2. Chains appropriate skills together
3. Passes outputs between skills as inputs
4. Makes real-time decisions (if this skill output is X, run that skill next)
5. Produces final hiring strategy + execution plan

## Workflows

### Workflow 1: FAST HIRE (30-45 days, known role family)

```
INPUT: "I need a backend engineer in 30 days. This is our 3rd backend hire."

COORDINATOR CHAIN:
  1. Playbook Lookup → Get "backend-engineer" playbook
  2. Hiring Motion Selector → "Direct hire + referral worked before (95% success)"
  3. Market Intelligence Scout → "SF backend market: WARM, 60-day expected fill"
  4. Velocity Accelerator → "30 days is aggressive. Probability: 65%. Recommend headhunter fallback."
  5. Sourcing Strategy Optimizer → "Sequence: Referral (days 1-10) → Direct outreach (10-25) → Headhunter (25-30)"
  6. Autonomous Batch Runner → "Ready to source. Will score 500 candidates in 2 hours."
  7. Channel Variant Generator → "Ready to generate outreach. 6 variants per candidate."
  8. Interview Gate Predictor → "Ready. Will flag candidates likely to pass/fail each gate."
  
OUTPUT PLAN:
  - Day 1-10: Run referral + network outreach (expect 8-12 candidates)
  - Day 10-25: Run batch sourcing (500 → 30 qualified)
  - Day 25-30: Intensive interviews, offers
  - Offer strategy: $230k + 1.2% equity (from Offer Dynamics)
  - Success probability: 78% (if headhunter backup needed by day 20)
```

### Workflow 2: EXPLORATORY HIRE (60-90 days, new role family)

```
INPUT: "I need a head of product. First time hiring this role."

COORDINATOR CHAIN:
  1. Job Requirement Analysis → Deep 18-dimension analysis of role
  2. ICP Builder → Create weighted rubric for "product leader"
  3. Signal Hierarchy Builder → "No history. Build from industry best practices, then we'll learn."
  4. Market Intelligence Scout → "Head of Product market: HOT. 90-day typical fill. High offers. Passive candidates rare."
  5. Hiring Motion Selector → "Recommend headhunter + equity sweetener (market is tight)"
  6. Sourcing Strategy Generator → "Channels: Headhunter → Warm network → LinkedIn"
  7. Sourcing Strategy Optimizer → "Sequence: Headhunter first (they have network). Back up with direct if stalled."
  8. Autonomous Batch Runner → "Not ready yet. Need to prove criteria first. Start with interviews."
  9. Interview Gate Predictor → "Build during first few interviews. Learn what matters."
  10. Signal Hierarchy Builder Loop → "After each interview, refine what signals matter."
  
OUTPUT PLAN:
  - Day 1-30: Deep sourcing via headhunter + network (expect 3-5 candidates)
  - Day 30-60: Extensive interviews. Validate what signals matter. Build Signal Hierarchy.
  - Day 60-90: Offer + close
  - Offer strategy: $250-300k + 1.0-1.5% equity (market premium)
  - After hire: Playbook created for "head-of-product". Next hire will be faster.
```

### Workflow 3: VOLUME HIRING (5+ roles in parallel)

```
INPUT: "Series A growth round. Need 10 engineers in 90 days."

COORDINATOR ORCHESTRATION:
  Phase 1 (Days 1-30): Prove playbooks on first hires
    - Hire 1 (backend): Full deep cycle (learn signals, channels)
    - Hire 2 (frontend): Similar but leverage learning
  
  Phase 2 (Days 30-60): Automate on proven playbooks
    - Hires 3-5: Use proven playbooks + Autonomous Batch Runner
    - Run 5 batch runners in parallel (no manual screening)
  
  Phase 3 (Days 60-90): Optimize and scale
    - Hires 6-10: Use optimized playbooks
    - Hiring Velocity Accelerator: "Hitting targets. Keep motion."
    - Batch Cohort Analyzer: Running continuously, feeding learnings back
  
OUTPUT PLAN:
  - Batch runners handle 80% of work (2000 candidates scored automatically)
  - Hiring managers focus only on interviews + decisions
  - System learns + improves with each hire
  - Expected velocity: Hire 1 each week (by week 5, possibly faster)
  - Cost per hire trending down (as playbooks mature)
```

### Workflow 4: STRATEGIC HIRE (C-suite, special role)

```
INPUT: "Hire VP Sales. Special dynamics: equity-heavy, network-dependent, needs CEO partnership."

COORDINATOR CHAIN:
  1. Job Requirement Analysis → Deep strategic analysis
  2. ICP Builder → Weighted rubric emphasizing cultural fit + execution
  3. Signal Hierarchy Builder → "No data yet. We'll build. This is a one-off hire, not a repeatable process."
  4. Hiring Motion Selector → "Recommend: Executive recruiter + personal CEO outreach (hybrid)"
  5. Market Intelligence Scout → "VP Sales market: SUPER HOT. 120-day typical. Offers are crazy ($300-400k + 0.5-1%)."
  6. Sourcing Strategy Optimizer → "Sequence: CEO personal network → Executive recruiter → Cold calls to VPs at competitors"
  7. Candidate Narrative Builder → "For each candidate: build detailed narrative about role + company + partnership"
  8. Offer Dynamics Calculator → "Market premium: +40% over market. Equity-heavy to align."
  
OUTPUT PLAN:
  - CEO personally reaches out to 10-15 candidates (days 1-15)
  - Recruiter parallel track (days 1-60)
  - Deep interviews (45-60 day cycle)
  - Offer: $300-350k + 1.0-1.5% (equity-focused)
  - Success probability: 65% (VP Sales market is competitive)
```

## Real-Time Decision Making

If Coordinator detects:

**"Hiring Motion Selector says 30 days is not achievable"** → 
  - Ask: "Do you want to extend timeline or increase budget?"
  - If budget increase: Recommend headhunter + premium offer
  - If timeline fixed: Warn "78% probability we miss this"

**"Market Intelligence Scout says market is on fire"** → 
  - Recommend: Higher salary + equity sweetener + mission-driven framing
  - Activate: Executive recruiter (not just direct hire)
  - Adjust: Candidate Narrative Builder emphasizes unique value of role

**"Batch Cohort Analyzer finds pattern"** → 
  - "70% of your successful hires came from these 3 companies"
  - Adjust: Sourcing Strategy for next role prioritizes these companies
  - Update: Playbook with learnings

## Implementation

```python
# Pseudocode
class AutonomousCoordinator:
    def run_hiring_workflow(self, context):
        # 1. Understand context
        role = context.role
        timeline = context.timeline
        budget = context.budget
        is_new_role_family = not context.playbook_exists
        
        # 2. Choose workflow type
        if is_new_role_family and timeline < 45:
            workflow = "EXPLORATORY_FAST" # compromise
        elif is_new_role_family:
            workflow = "EXPLORATORY"
        elif timeline < 45:
            workflow = "FAST"
        else:
            workflow = "STANDARD"
        
        # 3. Chain skills
        for step in workflow.steps:
            output = self.run_skill(step.skill, step.inputs)
            
            # 4. Real-time decisions
            if step.name == "Velocity Accelerator":
                if output.feasibility < 0.65:
                    if budget_flexible:
                        self.inject_skill("Hiring Motion Selector", force_premium_motion=true)
                    else:
                        self.warn("Timeline at risk. 60% success probability")
            
            # Pass output as input to next step
            workflow.steps[i+1].inputs = output
        
        # 5. Return execution plan
        return workflow.final_plan
```

## Sub-Agent Orchestration

When running Autonomous Coordinator:

```
Coordinator Agent (main orchestrator)
  ├─ Spawns Agent 1: Job Requirement Analysis
  ├─ Spawns Agent 2: Market Intelligence Scout (parallel)
  ├─ Spawns Agent 3: Hiring Motion Selector (waits for agents 1-2)
  └─ Chains remaining agents sequentially based on outputs
```

Each agent operates independently. Coordinator routes data between them.

## Frontier Sophistication

**Recursive Self-Improvement**:
- Each Coordinator run records which workflow succeeded
- Next coordinator run of same role family learns from previous runs
- "Last time Fast Hire worked 85%. Try that sequence again."

**Multi-Hypothesis Testing**:
- Run 2-3 different sourcing strategies in parallel (A/B test)
- Coordinator monitors which strategy is winning
- Double down on winner, sunset loser by day 20

**Predictive Preemption**:
- Coordinator predicts "If we don't hire by day X, we should pivot to motion Y"
- Proactively prepares motion Y in background (recruiter on standby, etc.)
- Reduces decision latency when switching is needed

**Feedback Loop Synthesis**:
- Every coordinator run + outcome feeds into system learning
- Signal Hierarchy updates continuously
- "That signal mattered more than we thought, increase weight"
