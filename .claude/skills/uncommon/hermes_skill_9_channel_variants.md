# Channel Variant Generator

One candidate, six voices. Generate LinkedIn peer message, email consultative, X/Twitter provocative, phone direct, Slack casual, Inmail professional. Predict response rate per channel.

## Workflow

**INPUT:** Candidate profile + background + recent activity + your role context

**OUTPUT:** Six channel variants + predicted response rate + recommended sequence

**PROCESS:**
1. Extract candidate hooks (recent role, GitHub repos, publications, talks, tweets)
2. Identify personal angle (mutual connection, shared background, cited work, same school)
3. LinkedIn variant (peer-to-peer, "saw your work on X, we're building similar")
4. Email variant (consultative, lead with problem they solved, ask for coffee)
5. X/Twitter variant (provocative, reference their own take, show you know them)
6. Phone variant (direct, 30-second opener, specific role detail)
7. Slack/Discord variant (community-native, casual, reference their community post)
8. Predict response rate per channel (based on historical data)
9. Recommend channel sequence (highest response first)

## Integration Points

- **Sourcing Strategy:** Uses outreach angles from strategy
- **Feedback Loop:** Tracks actual response rate vs predicted, updates predictions

## Output

```json
{
  "candidate": "...",
  "variants": {
    "linkedin": { "message": "...", "predicted_response": 0.35 },
    "email": { "message": "...", "predicted_response": 0.22 },
    "x": { "message": "...", "predicted_response": 0.15 },
    "phone": { "script": "...", "predicted_response": 0.45 }
  },
  "recommended_sequence": ["phone", "linkedin", "email"]
}
```

## Cost Model

- ~1-2k tokens per candidate
- Reused variants (same message used across all candidates in batch for that channel)

## Learning

Track actual response rate per channel. Update predictions quarterly based on real data.
