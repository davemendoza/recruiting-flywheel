---
name: layer-3-engagement-intelligence/channel-variant-generator
description: >
  Generate outreach variants tailored to each channel (LinkedIn, email, X,
  phone, InMail) for the same candidate, predicting response rate per channel
  per person. Trigger on: "write outreach for this candidate", "generate
  channel variants", or after screening candidates, before outreach goes out.
tools: Read, Write
user_invocable: true
---

# Channel-Specific Variant Generator

**Purpose**: Generate outreach variants optimized for each channel (LinkedIn, Email, X, Phone).

**When to use**: After screening candidates, before outreach.

## What It Does

Takes a candidate and generates channel-specific outreach:

**One Candidate → Six Variants**:
1. **LinkedIn message** — Peer-to-peer, mention their work
2. **Email** — Consultative, problem-focused
3. **X/Twitter** — Public mention, provocative angle
4. **Cold call script** — Direct, specific role details
5. **Warm intro** — Via mutual connection
6. **Inmail** — Professional, highlight fit

## Example

**Candidate**: Sarah (backend engineer, ex-Stripe, shipped infrastructure)

**Variants**:
- **LinkedIn**: "Sarah, saw your work on Stripe's billing infrastructure. We're solving similar scaling problems at [company]. Would love to grab coffee."
- **Email**: "Your infrastructure optimization at Stripe is exactly what we need. We're at the moment Stripe was in 2015. Interested in building the next generation?"
- **X**: "Real talk: most companies scale wrong. Sarah's work at Stripe proves it's possible to do it right. We're hiring."
- **Call**: "Hi Sarah, [mutual contact] mentioned you might be open to founding-stage opportunities..."

## Integration

Requires:
- **Candidate data** (background, signals)
- **Channel performance data** (what worked for similar candidates)

Feeds into:
- **Outreach execution** (you send via channels)
- **Response tracking** (measure which channel worked)
- **Feedback loop** (learn what resonates)

## Customization

- **Tone library** — Save successful tones per role family
- **Hook library** — What openings resonate?
- **Variant A/B testing** — Test different approaches

Track response rates by channel and variant to optimize future outreach.
