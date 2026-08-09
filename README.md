# Recruiting Flywheel

**AI-powered exponential recruiting system** that transforms hiring from sequential steps into a continuous, self-improving intelligence loop.

Built on Michal Juhas's [recruiting-skills](https://github.com/michaljuhas/recruiting-skills) foundation, then accelerated with orchestration, prediction, and feedback loops.

## What Makes This Exponential

Traditional recruiting skills are **sequential**: analyze → source → screen → outreach. Each step is independent.

The Recruiting Flywheel is **orchestrated**: all steps run in parallel, learn from each other, and improve with every hire.

### The Four Layers

#### Layer 1: Intake → Sourcing (Foundation)
Based on Michal's skills:
- **Job Requirement Analysis** — 18-dimension structured analysis
- **ICP Builder** — Turn JD into weighted scoring rubric
- **Job Seller** — Rewrite job ads, generate outreach hooks
- **Sourcing Strategy Generator** — Boolean searches, X-ray, channels

#### Layer 2: Decision Intelligence (First Exponential Move)
**Hiring Motion Selector** — Choose optimal hiring motion (direct hire, contract, advisor) based on your constraints and past win rates.

**Market Intelligence Scout** — Competitor hiring analysis, salary signals, skill scarcity, realistic fill time predictions.

**Signal Hierarchy Builder** — Learn what signals actually predict YOUR hires. Updates with every hire decision.

**Autonomous Batch Runner** — Chain search → enrich → score → rank without manual handoff. Runs 500 candidates, flags top 30.

#### Layer 3: Engagement Intelligence (The Acceleration)
**Channel-Specific Variant Generator** — One candidate, six voices (LinkedIn peer-to-peer, email consultative, X provocative, call direct). Predicts response rate per channel per person.

**Interview Gate Predictor** — "This person typically fails technical." Warns interviewers and suggests pre-screening questions.

**Candidate Narrative Builder** — Beyond rubric scoring. Tells the story interviewers need: trajectory, fit hypothesis, risk profile, validation questions.

**Hiring Manager Feedback Loop** — Every hire decision loops back. Updates Signal Hierarchy automatically.

#### Layer 4: Orchestration & Prediction (The Flywheel)
**Sourcing Strategy Optimizer** — Recommends channel priority based on role difficulty, market saturation, your past win rates, timeline.

**Hiring Velocity Accelerator** — "This strategy will give you N qualified candidates by day X. Speed vs quality trade-off."

**Batch Cohort Analyzer** — Across all sourced candidates, identify patterns. Which universities, companies, titles over-index in your hires?

**Offer Dynamics Calculator** — Predict offer acceptance rate and required premium. Avoids expensive misses.

---

## How It Compounds

Each hiring cycle:

1. **Sourcing gets smarter** — Next role benefits from Signal Hierarchy learned from last hire
2. **Screening gets faster** — Interview Gate Predictor flags risky candidates before you schedule
3. **Outreach gets warmer** — Candidate Narrative Builder gives interviewers the story, not the scorecard
4. **Predictions get better** — Cohort Analyzer identifies which sourcing channels actually work for YOUR team
5. **Velocity accelerates** — You know if this motion will hit your timeline before you start

By hire #5, you're operating on learned patterns. By hire #10, you have a playbook specific to your market, your team, your constraints.

---

## Quick Start

### Installation

```bash
# Clone the repo
git clone https://github.com/yourusername/recruiting-flywheel.git

# Option A: Project install (Claude Code)
cp -r recruiting-flywheel/.claude /path/to/your-recruiting-project/

# Option B: Global install (Claude Chat)
cp -r recruiting-flywheel/.claude ~/.claude
```

Then restart Claude or start a new conversation.

### First Workflow

```
1. "Analyze this job requirement" → Job Requirement Analysis
2. "What's the market like for this role?" → Market Intelligence Scout
3. "Build a scoring rubric" → ICP Builder + Signal Hierarchy Builder
4. "Where do I find these candidates?" → Sourcing Strategy + Hiring Motion Selector
5. "Run a batch sourcing" → Autonomous Batch Runner
6. "Write outreach" → Channel-Specific Variant Generator
7. "After they apply, score them" → Interview Gate Predictor + Candidate Narrative Builder
8. "Capture what we learned" → Hiring Manager Feedback Loop
```

---

## File Structure

```
recruiting-flywheel/
├── .claude/
│   ├── skills/
│   │   ├── layer-1-foundation/          (Michal's core skills + enhancements)
│   │   │   ├── job-requirement-analysis/
│   │   │   ├── candidate-icp-builder/
│   │   │   ├── job-seller/
│   │   │   └── sourcing-strategy-generator/
│   │   ├── layer-2-decision-intelligence/
│   │   │   ├── hiring-motion-selector/
│   │   │   ├── market-intelligence-scout/
│   │   │   ├── signal-hierarchy-builder/
│   │   │   └── autonomous-batch-runner/
│   │   ├── layer-3-engagement-intelligence/
│   │   │   ├── channel-variant-generator/
│   │   │   ├── interview-gate-predictor/
│   │   │   ├── candidate-narrative-builder/
│   │   │   └── feedback-loop-capture/
│   │   └── layer-4-orchestration/
│   │       ├── sourcing-strategy-optimizer/
│   │       ├── hiring-velocity-accelerator/
│   │       ├── batch-cohort-analyzer/
│   │       └── offer-dynamics-calculator/
│   ├── playbooks/
│   │   ├── example-software-engineer.md
│   │   ├── example-product-manager.md
│   │   └── template-new-role.md
│   └── resources/
│       ├── hiring-motion-matrix.md
│       ├── signal-hierarchy-template.md
│       └── channel-performance-guide.md
├── examples/
│   ├── example-job-analysis.md
│   ├── example-workflow-end-to-end.md
│   └── example-feedback-loop.md
├── docs/
│   ├── architecture.md
│   ├── skill-interconnections.md
│   └── feedback-loop-mechanics.md
└── README.md
```

---

## Key Concepts

### Feedback Loop
Every hiring outcome (offer accepted, offer declined, hire succeeded, hire fired) feeds back into:
- Signal Hierarchy (what signals predicted success/failure?)
- Channel Performance (which channels actually closed?)
- Hiring Motion Effectiveness (did this motion work for this role?)

This loop runs automatically. You just capture decisions when prompted.

### Playbooks
After hiring for a role type, save what worked:
- `.claude/playbooks/software-engineer.md` — Best channels, outreach tone, interview gates
- Playbooks are role-family specific. What worked for backend eng might not work for frontend.
- Playbooks become the default for next hiring in that family.

### Signal Hierarchy
Generic rubric: "communication, systems thinking, 5+ years experience"
Your Signal Hierarchy: "Came from Stripe, Figma, or Databricks (92% hire rate). Shipped shipping logic (88% hire rate). Sales background irrelevant (3% hire rate)."

Learned from your actual hires. Updated with each new role.

### Channel-Specific Variants
Same candidate, different approach:
- **LinkedIn**: Peer-to-peer, mention mutual connection or their work
- **Email**: Consultative, lead with problem they solved
- **X**: Provocative, lead with contrarian take they tweeted
- **Call**: Direct, mention role details, ask for time
- **Inmail**: Professional, highlight mutual interest

Predicted response rate differs by channel. System recommends which channel to use for which candidate.

---

## Architecture

### Skill Interdependencies

```
Job Requirement Analysis ──→ ICP Builder ──→ Sourcing Strategy
                                    ↓
                           Signal Hierarchy Builder
                                    ↓
Hiring Motion Selector ←─── Market Intelligence Scout
         ↓                          ↓
Autonomous Batch Runner ←─────────┘
         ↓
Channel Variant Generator ──→ Outreach (LinkedIn, Email, X, Call)
         ↓
Interview Gate Predictor ←─── Candidate Narrative Builder
         ↓
Hiring Manager Feedback Loop ←─────────────────┘
         ↓
[Updates: Signal Hierarchy, Channel Performance, Hiring Motion Effectiveness]
```

Each hire cycles through this. Each cycle, the system learns.

---

## Examples

### Example 1: Startup Hiring Motion
**Constraint**: 30-day timeline, $50k hiring budget, never hired eng before

Market Intelligence Scout: "For this stage, expect 90-day fill time. Adjust expectations or increase budget."

Hiring Motion Selector: "Best bet: active outreach + referral bonus. Direct hire (not contract). 40% likely to hire within timeline."

Sourcing Strategy: "Focus: YC-backed founders (high startup signal), ex-Meta (brand magnetism), CS students from Stanford/CMU (predictable signal set)."

### Example 2: Scaling Company Hiring
**Constraint**: 60-day timeline, $300k budget, hired 20 eng in last 2 years

Signal Hierarchy: "Your hires came 40% from Uber, 30% from Google, 20% from startups, 10% other. Your 90-day retention is 100%, 1-year retention 95%. Predictive signals: shipped infrastructure (98% retention), ex-Uber (94% retention), startup experience (88% retention)."

Sourcing Strategy: "Go 50/50 Uber and Google recruiters (proven channels). Skip startup recruiting, low retention."

Batch Cohort Analyzer: "Of your last 15 sourced, 12 came through LinkedIn, 2 through referral, 1 direct. LinkedIn outreach style: peer-to-peer, mention their GitHub. 45% response rate."

---

## Customization

### Capture Your Signal Hierarchy
After each hire:
1. "Why did we hire this person?"
2. "What surprised us?"
3. "What signals were wrong?"

Signal Hierarchy Builder compiles this into: "For this role family, these signals predict success. These don't. These are risk flags."

### Build Playbooks
Template in `.claude/playbooks/template-new-role.md`:
- **What Worked** — Best channels, outreach tone, sourcing keywords
- **What Didn't Work** — Channels to avoid, candidates who failed certain gates
- **Notes** — Tips for next hire in this family

### Channel Performance
As you outreach and track responses:
- Which channel had highest response rate?
- Which variant tone worked best?
- Which time of week got best opens?

System learns and optimizes next campaign.

---

## Why This Matters

**Old model**: Each role starts from scratch. You re-learn what works.

**Flywheel model**: By role #3, you have a playbook. By role #10, you have a system that gets faster and smarter with every hire.

**Compounding effect**:
- Role 1: 90-day fill time, 30% offer acceptance
- Role 5: 45-day fill time, 65% offer acceptance
- Role 10: 30-day fill time, 80% offer acceptance

Not because hiring got easier. Because you learned what works for YOUR market, YOUR team, YOUR constraints.

---

## Open Source & Community

This system is open-sourced because exponential recruiting shouldn't be locked behind paywalls.

**Contribute**: Found a gap in the feedback loops? Improved a signal hierarchy template? Submit a PR or open an issue.

**Share your playbooks**: What worked for your team? Submit anonymized playbooks (no candidate names, no salary info) so others learn faster.

**Report patterns**: "Signal Hierarchy Builder missed X" or "Channel Variant Generator could predict Y better" — issues help everyone.

---

## Acknowledgments

Built on [recruiting-skills](https://github.com/michaljuhas/recruiting-skills) by Michal Juhas. His foundation made this exponential architecture possible.

---

## License

MIT — Use freely, share freely, improve openly.

---

## Contact & Support

Questions? Found a bug? Have a playbook to share?

- Open an issue on GitHub
- Check the docs/ folder for detailed architecture
- See examples/ for workflows end-to-end

Happy hiring.
