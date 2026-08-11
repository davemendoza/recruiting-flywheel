# Sourcing Strategy Generator

Map where candidates congregate. Generate Boolean searches, community directories, conference rosters, and outreach angles. Feed into Autonomous Batch Runner for execution.

## Workflow

**INPUT:** Job Requirement Analysis + skill taxonomy + market context

**OUTPUT:** Sourcing playbook (Boolean searches, channels, communities, search variants)

**PROCESS:**
1. Identify signal surfaces (GitHub orgs, arXiv communities, LinkedIn skill groups, conferences)
2. Build Boolean search strings (LinkedIn, GitHub, Semantic Scholar, Twitter)
3. Map community congregations (Slack, Discord, newsletters, Reddit)
4. Identify conference speaker rosters (most recent, relevant)
5. Generate outreach angles per channel (what hook resonates on X vs LinkedIn vs email?)
6. Prioritize by candidate density + quality
7. Create search variants (different keyword combinations to exhaust search space)

## Integration Points

- **Autonomous Batch Runner:** Executes search variants, enriches, scores
- **Channel Variant Generator:** Uses outreach angles from this strategy
- **Feedback Loop:** Tracks which channels produced hires

## Output (Searchable Playbook)

```json
{
  "role": "...",
  "primary_channels": [
    { "channel": "LinkedIn", "search": "...", "expected_volume": 500 },
    { "channel": "GitHub", "search": "...", "expected_volume": 150 }
  ],
  "communities": [
    { "community": "...", "link": "...", "member_count": N }
  ],
  "search_variants": [...]
}
```

## Cost Model

- Sourcing strategy computed once, reused for entire search campaign
- ~2-3k tokens
- Autonomous Batch Runner executes searches, no additional Claude cost

## Learning

Track: which channels produced hires? Which Boolean variants got best conversion? Update playbook monthly.
