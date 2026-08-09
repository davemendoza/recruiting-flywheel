# Recruiting Flywheel Architecture

## System Design Principles

### 1. Layered Competence
- **Layer 1**: Foundation (Michal's skills + enhancements)
- **Layer 2**: Decision Intelligence (choose strategy)
- **Layer 3**: Engagement Intelligence (execute + predict)
- **Layer 4**: Orchestration (automate, learn, optimize)

Each layer can be used independently, but they're most powerful together.

### 2. Continuous Learning Loop
```
Hire Outcome
    ↓
Signal Hierarchy Updated
    ↓
Next Sourcing Smarter
    ↓
Next Screening Faster
    ↓
Next Hiring Velocity Better
    ↓
Hire Outcome (improved)
```

Every hire teaches the system. Every teaching improves the next hiring cycle.

### 3. Feedback Velocity
- Fast feedback (within hiring cycle): Channel performance, Interview gate accuracy
- Medium feedback (role family level): Signal hierarchy, Offer dynamics
- Slow feedback (system level): Hiring motion effectiveness, Market signal reliability

---

## Skill Interdependencies

### Data Flows

```
JOB REQUIREMENT ANALYSIS
    ↓ (18-dimension breakdown)
ICP BUILDER + SIGNAL HIERARCHY BUILDER
    ↓ (rubric + signals that predict success)
HIRING MOTION SELECTOR ← MARKET INTELLIGENCE SCOUT
    ↓                            ↓
(optimal motion + timing)   (market conditions)
    ↓
SOURCING STRATEGY GENERATOR
    ↓ (channels, keywords, search strings)
AUTONOMOUS BATCH RUNNER
    ↓ (search → enrich → score → rank)
CHANNEL-SPECIFIC VARIANT GENERATOR
    ↓ (LinkedIn, Email, X, Call variants)
(Outreach executed)
    ↓ (candidates respond)
INTERVIEW GATE PREDICTOR + CANDIDATE NARRATIVE BUILDER
    ↓ (screening + storytelling)
HIRING MANAGER INTERVIEWS
    ↓ (hiring decision)
HIRING MANAGER FEEDBACK LOOP
    ↓ (capture: why hired? what surprised? signal accuracy?)
[SYSTEM LEARNS]
    ↓
SIGNAL HIERARCHY UPDATED
    ↓
SOURCING STRATEGY OPTIMIZER + BATCH COHORT ANALYZER
    ↓ (next role learns from this hire)
NEXT HIRE CYCLE BEGINS (SMARTER)
```

### What Each Layer Depends On

**Layer 1 (Foundation)**:
- JD
- Your past role examples
- Your tone preferences

**Layer 2 (Decision Intelligence)**:
- Layer 1 outputs (ICP, strategy)
- Your hiring history (past motions, outcomes)
- Market data (competitor hiring, salary signals)

**Layer 3 (Engagement Intelligence)**:
- Layer 2 outputs (chosen motion, strategy)
- Layer 1 outputs (strategy, ICP)
- Your interview history (what worked, what failed)
- Candidate data (backgrounds, signals)

**Layer 4 (Orchestration)**:
- All Layer 2 + 3 outputs
- Your full hiring history (patterns across roles)
- Market trends (changes in hiring difficulty)
- Performance data (who succeeded, who left)

---

## Feedback Loop Mechanics

### The Core Loop (Happens After Every Hire)

1. **Capture**: "Why did we hire this person?"
   - Signal checklist: Did they have the signals we predicted?
   - Narrative accuracy: Did the story we told about them hold up?
   - Motion performance: Did this motion deliver as expected?

2. **Analyze**: System compares prediction vs. outcome
   - Which signals actually predicted success?
   - Which signals were noise?
   - Which interview gates worked?

3. **Learn**: Signal Hierarchy + Hiring Motion effectiveness updates
   - "Signals X and Y predict success. Signal Z doesn't."
   - "Hiring motion A works 80% of the time for this role family."

4. **Apply**: Next hire of this family uses learned patterns
   - Sourcing prioritizes candidates with signals X, Y
   - Outreach tone learned from last successful hire
   - Interview gates refined from what worked before

### Time Horizons

**Immediate (This Hire)**:
- Interview Gate Predictor learns from this hiring cycle
- Candidate Narrative Builder improves narratives based on interviews

**Short-term (Same Role Family, Next 2-3 Months)**:
- Signal Hierarchy refines
- Sourcing Strategy Optimizer suggests channel improvements
- Hiring Motion Selector learns success rates

**Medium-term (Your Company, Next 6-12 Months)**:
- Batch Cohort Analyzer identifies patterns across roles
- Market Intelligence Scout refines predictions
- Playbooks stabilize (now prescriptive, not descriptive)

**Long-term (Your System, Year 1-2)**:
- Hiring velocity measurably accelerates
- Offer acceptance rates increase
- Time-to-fill decreases
- Hire quality/retention improves

---

## Performance Metrics

Track these to see the flywheel working:

### Input Metrics (What You Control)
- **Time invested**: Hours spent sourcing this role
- **Budget invested**: $ spent on recruiter, referral bonus, etc.
- **Motion chosen**: Direct hire / Contract / Recruiter / etc.
- **Channels used**: LinkedIn, referral, recruiter, X, direct

### Process Metrics (How the System Performs)
- **Response rate by channel**: % who respond to outreach
- **Screening conversion**: % of sourced → interview → offer
- **Interview gate accuracy**: % of predictions that held true
- **Narrative accuracy**: Did we predict their trajectory/fit correctly?

### Output Metrics (What Matters)
- **Time-to-fill**: Days from "we need someone" to offer accepted
- **Cost-per-hire**: Total $ / 1 hire
- **Offer acceptance rate**: % of offers → accepted
- **Hire quality**: 30/60/90 day performance rating
- **Hire retention**: % still employed at 6mo / 1yr / 2yr

### Flywheel Metrics (Is It Accelerating?)
- **Velocity trend**: Is time-to-fill decreasing? (should go 90d → 60d → 45d → 30d)
- **Cost trend**: Is cost-per-hire decreasing? (should trend down)
- **Quality trend**: Is hire quality increasing? (should stabilize at high retention)
- **Signal accuracy**: Are predicted signals actually predicting outcomes?
- **Motion success rate**: Is your best motion getting more reliable?

---

## Integration Points

### With Existing Tools

**If you use ATS** (Greenhouse, Lever, Workable):
- Candidate data imports into Signal Hierarchy Builder
- Offer acceptance/rejection data feeds Feedback Loop

**If you use Slack or Email**:
- Outreach variants generated, you paste to channels
- Response tracking (manual or automated) feeds system

**If you use LinkedIn Recruiter**:
- Search strings generated by Sourcing Strategy
- You run searches, results feed Autonomous Batch Runner

**If you have playbooks**:
- Existing playbooks import into system as training data
- System refines and improves them with each hire

---

## Scaling the System

### Stage 1: Single Hiring Manager
- You run all skills manually
- Build 1-2 playbooks for your role families
- System learns from your hiring

### Stage 2: Hiring Team (2-3 managers)
- Playbooks shared across team
- Signal Hierarchy learned jointly
- Autonomous Batch Runner runs for every requisition

### Stage 3: Recruiting Function (5+ managers)
- Sourcing Strategy Optimizer runs centrally
- Channel performance shared across roles
- Hiring Motion decisions made systematically
- Batch Cohort Analyzer identifies company-wide patterns

### Stage 4: Enterprise (10+ concurrent hires)
- Full automation: Autonomous Batch Runner for all roles
- Real-time hiring velocity dashboard
- Market Intelligence alerts (market conditions changing)
- Predictive forecasting (if we use motion X, we'll hire in Y days for $Z)

---

## Customization Points

### Things to Add to YOUR System

1. **Playbooks** (`.claude/playbooks/`)
   - After every role hire, save what worked
   - Role families: engineering, sales, ops, design, leadership

2. **Signal Hierarchy** (`.claude/resources/signal-hierarchy.md`)
   - Update after every hire
   - What signals actually predicted success in YOUR hires?

3. **Examples** (`.claude/skills/*/my-examples/`)
   - Save your best ICP rubrics, job ads, outreach emails
   - Skills learn from your style and preferences

4. **Market Intelligence** (`.claude/resources/market-data.md`)
   - Track market conditions for role families you hire for
   - Salary trends, competitor activity, talent availability

---

## When to Use Which Layer

**Need to analyze a job?** → Layer 1 (Job Requirement Analysis)

**Need to decide on hiring motion?** → Layer 2 (Hiring Motion Selector)

**Ready to source candidates?** → Layers 2-3 (Sourcing Strategy → Batch Runner → Outreach)

**About to interview?** → Layer 3 (Candidate Narrative Builder)

**Done hiring, want to improve?** → Layer 4 (Feedback Loop → Learning)

**Ready to optimize across all roles?** → Layer 4 (Sourcing Strategy Optimizer + Cohort Analyzer)

---

## Common Workflows

### Fast Hire (30-45 days, known role family)
1. Consult playbook (`.claude/playbooks/your-role.md`)
2. Hiring Motion Selector: Recommend motion
3. Run Autonomous Batch Runner with proven channel
4. Channel Variant Generator for outreach
5. Interview with Candidate Narratives
6. Offer + Feedback Loop capture

### Exploratory Hire (60-90 days, new role family)
1. Job Requirement Analysis (deep dive)
2. ICP Builder → Signal Hierarchy Builder (what signals matter?)
3. Hiring Motion Selector (start conservative)
4. Sourcing Strategy Generator (try multiple channels)
5. Batch Runner + Variant Generator
6. Extensive Interview Gate Predictor (learn what works)
7. Feedback Loop → Create playbook for next hire in this family

### Volume Hiring (multiple roles in parallel)
1. Hire 1: Prove playbook (deep cycle)
2. Hire 2-3: Use playbook (leverage learning)
3. Hire 4+: Fully automated (Autonomous Batch Runner, playbook-driven)
4. Run Batch Cohort Analyzer across all roles (identify patterns)
5. Sourcing Strategy Optimizer refines channels for all roles
6. Offer Dynamics Calculator prevents bidding wars

---

## Troubleshooting

### "Signal Hierarchy says X, but that person failed"
- Add to feedback loop: "What went wrong with this signal?"
- Maybe signal matters differently at different levels
- Maybe signal changed in market
- Update playbook with revised understanding

### "Hiring motion A worked great before, now failing"
- Market conditions changed (check Market Intelligence Scout)
- Talent pool shifted
- Your brand changed (startup → scaling)
- Update playbook and try motion B

### "Candidates love us but don't accept offers"
- Offer Dynamics Calculator: Is offer too low?
- Candidate Narrative Builder: Are we mis-signaling the role?
- Check feedback loop: "Why did they decline?"

### "We source lots of candidates but few interview well"
- Interview Gate Predictor might be off (recalibrate)
- Screening criteria too loose (tighten Signal Hierarchy)
- Role expectations unclear (revisit ICP Builder)
