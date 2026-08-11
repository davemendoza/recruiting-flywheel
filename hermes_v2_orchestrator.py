"""
Hermes V2.0 — recruiting-flywheel orchestrator.

Chains recruiting-flywheel skills (batch scoring, evidence gathering, outreach
variants, candidate narratives, signal-hierarchy learning) with:
  - prompt caching (cache_control: ephemeral) on gathered candidate evidence
  - multi-model dispatch (Haiku/Sonnet/Opus by reasoning complexity)
  - per-call token logging to token_log.jsonl
  - early exit when Step 1 already surfaces a saturated TIER_1 top 5

NOTE: "12 recruiting-flywheel skills" = this repo's own Layer 2 + Layer 3 +
Layer 4 skills (4 each, see README.md / .claude/skills/). Only 5 of the 12
are wired in here: Autonomous Batch Runner, Signal Hierarchy Builder,
Channel-Specific Variant Generator, Candidate Narrative Builder, Hiring
Manager Feedback Loop. Their system prompts are loaded verbatim from the
real .claude/skills/**/SKILL.md files at import time (see _load_skill below)
— not paraphrased. The other 7 (Hiring Motion Selector, Market Intelligence
Scout, Interview Gate Predictor, Sourcing Strategy Optimizer, Hiring
Velocity Accelerator, Batch Cohort Analyzer, Offer Dynamics Calculator)
are not implemented. Neither is this repo's own backend/autonomous-
coordinator.md meta-orchestrator spec, which this file overlaps with and
was built without first reading — see chat history. Wire in the rest by
following the same call_claude_routed / evidence_cache / _load_skill
pattern once asked for.
"""

import anthropic
import asyncio
import json
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv

from backend.mcp_server import RecruitingFlywheelMCP
from backend.skills_impl import (
    HiringMotionSelector, MarketIntelligenceScout, InterviewGatePredictor,
    HiringManagerFeedbackLoop, BatchCohortAnalyzer, HiringVelocityAccelerator,
    OfferDynamicsCalculator
)
from backend.enrichment import CandidateEnricher
from backend.cache_store import CacheStore

load_dotenv()

_SKILLS_DIR = Path(__file__).parent / ".claude" / "skills"


def _load_skill(relative_path: str) -> str:
    """Load a SKILL.md file's exact text — never paraphrased. Fails loudly
    if this repo's skill files move, rather than silently falling back to
    an invented prompt."""
    path = _SKILLS_DIR / relative_path
    return path.read_text()


SKILL_AUTONOMOUS_BATCH_RUNNER = _load_skill("layer-2-decision-intelligence/autonomous-batch-runner/SKILL.md")
SKILL_SIGNAL_HIERARCHY_BUILDER = _load_skill("layer-2-decision-intelligence/signal-hierarchy-builder/SKILL.md")
SKILL_CHANNEL_VARIANT_GENERATOR = _load_skill("layer-3-engagement-intelligence/channel-variant-generator/SKILL.md")
SKILL_CANDIDATE_NARRATIVE_BUILDER = _load_skill("layer-3-engagement-intelligence/candidate-narrative-builder/SKILL.md")
# hiring_manager_feedback_loop() has no SKILL_ constant: per its own SKILL.md
# ("Hiring Manager Feedback Loop"), it's pure data capture (append an outcome,
# feed it to downstream skills) with no generative step, so it never calls
# call_claude and has no system prompt to load.

# Verified against the live key 2026-08-10 — claude-*-4-1/20250514-style IDs
# 404'd; these are the account's real available model IDs.
HAIKU = "claude-haiku-4-5-20251001"
SONNET = "claude-sonnet-4-6"
OPUS = "claude-opus-4-6"


class TokenLogger:
    """Logs every API call's token usage to a JSONL file and keeps an
    in-memory copy so callers can compute run-level aggregates."""

    def __init__(self, output_file: str = "token_log.jsonl"):
        self.output_file = output_file
        self.entries: List[Dict] = []

    def log(self, step: str, tokens_in: int, tokens_out: int, model: str, cache_hit: bool = False):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "step": step,
            "model": model,
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            "cache_hit": cache_hit,
        }
        self.entries.append(entry)
        with open(self.output_file, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def total_tokens(self) -> int:
        return sum(e["tokens_in"] + e["tokens_out"] for e in self.entries)

    def call_count(self) -> int:
        return len(self.entries)

    def cache_hit_rate(self) -> float:
        if not self.entries:
            return 0.0
        return sum(1 for e in self.entries if e["cache_hit"]) / len(self.entries)

    def tokens_by_step(self) -> Dict[str, int]:
        by_step: Dict[str, int] = {}
        for e in self.entries:
            by_step[e["step"]] = by_step.get(e["step"], 0) + e["tokens_in"] + e["tokens_out"]
        return by_step


_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\}|\[.*?\])\s*```", re.DOTALL)
_BRACE_RE = re.compile(r"(\{.*\}|\[.*\])", re.DOTALL)


def _parse_json(text: str, fallback):
    """Extract JSON from a Claude response.

    Measured against a live Sonnet response (2026-08-10): asked to "Return
    JSON", the model instead opened with several paragraphs of scoring
    rationale — a markdown table, a checklist — and only THEN emitted a
    ```json fenced block, followed by more prose. A naive `text.startswith
    ("```")` strip (or a bare json.loads) fails on that shape and silently
    falls back to un-scored data. This tries, in order: (1) direct parse,
    (2) the first ```json fenced block anywhere in the text, (3) the
    substring from the first '{' or '[' to the last matching '}'/']'.
    """
    cleaned = text.strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    fence_match = _FENCE_RE.search(cleaned)
    if fence_match:
        try:
            return json.loads(fence_match.group(1))
        except json.JSONDecodeError:
            pass

    brace_match = _BRACE_RE.search(cleaned)
    if brace_match:
        try:
            return json.loads(brace_match.group(1))
        except json.JSONDecodeError:
            pass

    return fallback


class HermesOrchestrator:
    def __init__(self, api_key: Optional[str] = None, mcp: Optional[RecruitingFlywheelMCP] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.model = SONNET  # default / fallback model
        self.token_logger = TokenLogger()
        self.mcp = mcp or RecruitingFlywheelMCP()

        # Enrich-once-cache-reuse: one real Claude call per unique
        # candidate (CandidateEnricher), persisted to disk (CacheStore),
        # read for free by every skill and pipeline step afterward.
        self.cache = CacheStore()
        self.enricher = CandidateEnricher(api_key=self.api_key, cache_store=self.cache)

        # Instantiate all 7 recruiting workflow skills
        self.hiring_motion_selector = HiringMotionSelector()
        self.market_intelligence_scout = MarketIntelligenceScout()
        self.interview_gate_predictor = InterviewGatePredictor()
        self.hiring_manager_feedback_loop = HiringManagerFeedbackLoop()
        self.batch_cohort_analyzer = BatchCohortAnalyzer()
        self.hiring_velocity_accelerator = HiringVelocityAccelerator()
        self.offer_dynamics_calculator = OfferDynamicsCalculator()

    # ---------------------------------------------------------------- calls

    def call_claude(self, system_prompt: str, user_input: str, step_name: str,
                     model: Optional[str] = None, cache_evidence: Optional[str] = None) -> str:
        """Single Claude call with optional evidence caching."""
        model = model or self.model

        # Prompt caching is prefix-based: the cache is keyed on everything up
        # to and including the cache_control-marked block. If any block
        # BEFORE the marked one varies between calls (e.g. system_prompt
        # embedding a role name that changes per call), the whole prefix
        # hash changes and the cache never hits — even when the marked
        # block's own text is byte-identical. So the cached block must
        # always be first; anything that can legitimately vary per call
        # (system_prompt) goes after it, outside the cached prefix.
        system_blocks = []
        if cache_evidence:
            system_blocks.append({
                "type": "text",
                "text": f"CACHED EVIDENCE:\n{cache_evidence}",
                "cache_control": {"type": "ephemeral"},
            })
        system_blocks.append({"type": "text", "text": system_prompt})

        response = self.client.messages.create(
            model=model,
            max_tokens=2000,
            system=system_blocks,
            messages=[{"role": "user", "content": user_input}],
        )

        tokens_in = response.usage.input_tokens
        tokens_out = response.usage.output_tokens
        cache_hit = getattr(response.usage, "cache_read_input_tokens", 0) > 0

        self.token_logger.log(step_name, tokens_in, tokens_out, model, cache_hit)

        return response.content[0].text

    def route_model(self, reasoning_complexity: str) -> str:
        """LOW -> Haiku (formatting/selection tasks), HIGH -> Opus (pattern
        learning across hire/reject history), else -> Sonnet."""
        if reasoning_complexity == "LOW":
            return HAIKU
        if reasoning_complexity == "HIGH":
            return OPUS
        return SONNET

    def call_claude_routed(self, system_prompt: str, user_input: str, step_name: str,
                            reasoning_complexity: str = "MEDIUM",
                            cache_evidence: Optional[str] = None) -> str:
        model = self.route_model(reasoning_complexity)
        return self.call_claude(system_prompt, user_input, step_name, model=model, cache_evidence=cache_evidence)

    # ------------------------------------------------------- step 0: enrichment

    def _enrich_and_cache(self, candidates: List[Dict]) -> Dict[str, Dict]:
        """Enrich each candidate ONCE (cache-checked first) instead of an
        inline Claude call per pipeline step. Replaces the old
        gather_evidence() — same "call once, reuse everywhere" slot, but
        the call now goes through CandidateEnricher/CacheStore so a repeat
        candidate never re-triggers the API at all, even across runs.
        Returns name -> enriched_profile for local reuse by every skill and
        by step_2/step_3's prompt-cache evidence block.
        """
        enriched: Dict[str, Dict] = {}
        for candidate in candidates:
            name = candidate.get("name", "")
            cache_key = self.cache.make_key(name, candidate.get("company", ""), candidate.get("title", ""))
            if self.cache.exists(cache_key):
                profile = self.cache.get(cache_key)
            else:
                # enrich() persists to self.cache internally (same
                # CacheStore instance) — no separate self.cache.set() here.
                profile = self.enricher.enrich(candidate)
            enriched[name] = profile
        return enriched

    # -------------------------------------------------- step 1: batch runner

    async def _process_cohort(self, cohort_id: int, candidates: List[Dict],
                               search_strategy: str, signal_hierarchy: str) -> Dict:
        """Score one cohort. call_claude is a blocking network call, so it
        runs in a worker thread via asyncio.to_thread — without that, awaiting
        a coroutine that never actually yields would serialize every cohort
        behind the last one and the 'parallel' cohort split would do nothing."""
        system_prompt = f"""{SKILL_AUTONOMOUS_BATCH_RUNNER}

---
TASK: You are Cohort {cohort_id}. Score, rank, and flag the {len(candidates)} candidates below per the process described above (Score against Signal Hierarchy -> Rank -> Flag outliers).

Respond with ONLY this JSON object — no analysis, no markdown table, no commentary before or after it:
{{"candidates": [{{"name": "...", "score": X, "tier": "TIER_1|STRONG|HM_SCREEN|PASS", "outlier": true|false, "notes": "..."}}]}}"""

        user_input = f"""Search Strategy: {search_strategy}
Signal Hierarchy: {signal_hierarchy}
Candidates: {json.dumps(candidates)}

Score each candidate."""

        result = await asyncio.to_thread(
            self.call_claude, system_prompt, user_input, f"batch_runner_cohort_{cohort_id}"
        )
        return _parse_json(result, fallback={"candidates": candidates})

    async def batch_runner_parallel(self, candidates: List[Dict], search_strategy: str,
                                     signal_hierarchy: str) -> List[Dict]:
        cohort_size = max(1, len(candidates) // 5)
        cohorts = [candidates[i:i + cohort_size] for i in range(0, len(candidates), cohort_size)]

        tasks = [
            self._process_cohort(i, cohort, search_strategy, signal_hierarchy)
            for i, cohort in enumerate(cohorts)
        ]
        results = await asyncio.gather(*tasks)

        merged: List[Dict] = []
        for result in results:
            merged.extend(result.get("candidates", []))

        return sorted(merged, key=lambda x: x.get("score", 0), reverse=True)

    def step_1_batch_runner(self, candidates: List[Dict], search_strategy: str,
                             signal_hierarchy: str) -> List[Dict]:
        print(f"Step 1: Batch Runner (parallel, {len(candidates)} candidates)...")
        ranked = asyncio.run(self.batch_runner_parallel(candidates, search_strategy, signal_hierarchy))
        return ranked[:30]

    # ------------------------------------------ step 2/3: variants + narratives

    def step_2_channel_variants(self, candidates: List[Dict],
                                 evidence_cache: Optional[Dict[str, str]] = None,
                                 reasoning_complexity: str = "LOW") -> List[Dict]:
        """Generate 6 outreach variants per candidate. Formatting into 6
        channel shapes off evidence that's already been gathered is a LOW-
        complexity task -> Haiku by default."""
        print("Step 2: Channel Variant Generator...")
        evidence_cache = evidence_cache or {}

        results = []
        for candidate in candidates[:10]:
            name = candidate.get("name")
            cached_ev = evidence_cache.get(name, "")

            system_prompt = f"""{SKILL_CHANNEL_VARIANT_GENERATOR}

---
TASK: Generate the 6 variants described above (LinkedIn message, Email, X/Twitter, Cold call script, Warm intro, Inmail) for this candidate, using the cached evidence.

Respond with ONLY this JSON object, no analysis or commentary: {{"name": "...", "variants": {{"linkedin": "...", "email": "...", "twitter": "...", "call": "...", "warm_intro": "...", "inmail": "..."}}}}"""
            user_input = f"Candidate: {name}\n\nGenerate 6 variants."

            result = self.call_claude_routed(
                system_prompt, user_input, "step_2_variants",
                reasoning_complexity=reasoning_complexity, cache_evidence=cached_ev,
            )
            results.append(_parse_json(result, fallback={"name": name, "variants": {}, "parse_error": True}))

        return results

    def step_3_narratives(self, candidates: List[Dict],
                           evidence_cache: Optional[Dict[str, str]] = None,
                           reasoning_complexity: str = "MEDIUM") -> List[Dict]:
        """Build career narratives + interview questions. Storytelling from
        evidence is MEDIUM complexity -> Sonnet by default."""
        print("Step 3: Candidate Narrative Builder...")
        evidence_cache = evidence_cache or {}

        results = []
        for candidate in candidates[:10]:
            name = candidate.get("name")
            cached_ev = evidence_cache.get(name, "")

            system_prompt = f"""{SKILL_CANDIDATE_NARRATIVE_BUILDER}

---
TASK: Build the narrative described above for this candidate, using the cached evidence. Omit "Recommended Offer Strategy" — that belongs to the Offer Dynamics Calculator skill, not this one.

Respond with ONLY this JSON object, no analysis or commentary: {{"name": "...", "trajectory": "...", "why_this_role": "...", "fit_hypothesis": "...", "risk_profile": "...", "validation_questions": ["..."], "prediction": {{"stay_2yr_probability": 0.0, "performance_probability": 0.0, "offer_acceptance_probability": 0.0}}}}"""
            user_input = f"Candidate: {name}\n\nBuild narrative."

            result = self.call_claude_routed(
                system_prompt, user_input, "step_3_narratives",
                reasoning_complexity=reasoning_complexity, cache_evidence=cached_ev,
            )
            results.append(_parse_json(result, fallback={
                "name": name, "trajectory": "", "why_this_role": "", "fit_hypothesis": "",
                "risk_profile": "", "validation_questions": [], "prediction": {}, "parse_error": True,
            }))

        return results

    # --------------------------------------------- signal hierarchy learning

    def signal_hierarchy_builder(self, past_hires: List[Dict], past_rejects: List[Dict]) -> Dict:
        """Learn which signals predict hires vs. rejects for THIS employer.
        Pattern-mining across a hire/reject history is HIGH complexity -> Opus."""
        system_prompt = f"""{SKILL_SIGNAL_HIERARCHY_BUILDER}

---
TASK: Analyze the hire vs reject patterns below per the method described above, in the same three-category shape as the worked example (Predictive Signals with success rate + sample size, Weak Signals with a correlation note, Risk Signals with success rate when present).

Respond with ONLY this JSON object, no analysis or commentary:
{{"predictive_signals": [{{"name": "...", "success_rate": 0.0, "sample_size": 0}}], "weak_signals": [{{"name": "...", "note": "..."}}], "risk_signals": [{{"name": "...", "success_rate_if_present": 0.0}}]}}"""

        user_input = f"""Past Hires: {json.dumps(past_hires[:5])}
Past Rejects: {json.dumps(past_rejects[:5])}

Learn which signals differentiate them."""

        result = self.call_claude_routed(system_prompt, user_input, "signal_hierarchy", reasoning_complexity="HIGH")
        return _parse_json(result, fallback={"predictive_signals": [], "weak_signals": [], "risk_signals": []})

    def hiring_manager_feedback_loop(self, candidate: Dict, hire_outcome: str,
                                      output_file: str = "hire_outcomes.jsonl") -> None:
        """Append a hire/reject/withdraw outcome. This is the training
        signal signal_hierarchy_builder consumes on the next run."""
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "candidate": candidate.get("name"),
            "outcome": hire_outcome,  # "hired", "rejected", "withdrawn"
        }
        with open(output_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
        print(f"Outcome logged: {candidate.get('name')} -> {hire_outcome}")

    # ------------------------------------------------------- MCP read/write

    # Frontier-lab company names recognized as the "frontier_lab_experience"
    # signal below. Matched case-insensitively against candidate["company"].
    _FRONTIER_LABS = {
        "anthropic", "openai", "thinking machines lab", "deepmind",
        "google deepmind", "mistral", "meta ai",
    }

    def _signals_present(self, candidate: Dict) -> List[str]:
        """Derive signal names from fields actually present on the
        candidate record — never invented, so this only ever reports
        signals the pipeline had real evidence for."""
        signals = []
        if candidate.get("github_handle"):
            signals.append("active_github")
        if str(candidate.get("company", "")).strip().lower() in self._FRONTIER_LABS:
            signals.append("frontier_lab_experience")
        if candidate.get("linkedin_url"):
            signals.append("warm_intro_path")
        return signals

    def _record_outcomes(self, ranked: List[Dict], candidates: List[Dict], role_family: str) -> None:
        """Write each ranked candidate's tier back to MCP as a hiring
        decision, folding it into the persisted signal hierarchy for
        role_family. This is the write half of the read/write loop —
        hiring_manager_feedback_loop() above logs to a local JSONL file
        that nothing reads back; this writes through the MCP server so the
        NEXT run's get_signal_hierarchy() call in run_pipeline() sees it.

        Tier -> decision is a simple stand-in for a real hiring-manager
        verdict (TIER_1/STRONG count as "hire", everything else "reject")
        since this pipeline only ranks candidates and never observes an
        actual hire/reject outcome.
        """
        candidates_by_name = {c.get("name"): c for c in candidates}
        for c in ranked:
            name = c.get("name")
            decision = "hire" if c.get("tier") in ("TIER_1", "STRONG") else "reject"
            original = candidates_by_name.get(name, {})
            self.mcp.record_hiring_decision(
                candidate_name=name,
                role_family=role_family,
                decision=decision,
                reason=c.get("notes", ""),
                signals_present=self._signals_present(original),
            )
        print(f"Step 4: Recorded {len(ranked)} hiring decisions to MCP for role_family='{role_family}'.")

    # -------------------------------------------------- step 2: apply skills

    def _apply_skills_to_candidates(self, candidates: List[Dict], role_title: str = "staff-ml-engineer",
                                     seniority: str = "mid", geography: str = "sf",
                                     time_to_fill_goal_days: int = 60, current_pipeline_size: int = 5,
                                     enriched_profiles: Optional[Dict[str, Dict]] = None) -> None:
        """Apply all 7 recruiting workflow skills to each candidate, local
        and free — no Claude call in this method. Stores results in
        candidate['skill_results'][skill_name].

        enriched_profiles (name -> cached CandidateEnricher output, built
        once per pipeline run by _enrich_and_cache) is passed through as an
        extra kwarg on every skill call so a skill CAN read the deep
        evidence base. The existing named kwargs (candidate_tier, market
        data, etc.) that actually drive each skill's computation today are
        left untouched — this only adds new data, it doesn't replace the
        parameters the skills already key off.
        """
        enriched_profiles = enriched_profiles or {}
        for candidate in candidates:
            if "skill_results" not in candidate:
                candidate["skill_results"] = {}

            candidate_tier = candidate.get("tier", "PASS")
            enriched_profile = enriched_profiles.get(candidate.get("name"), {})
            context = {
                "role_title": role_title,
                "seniority": seniority,
                "geography": geography,
                "time_to_fill_goal_days": time_to_fill_goal_days,
                "current_pipeline_size": current_pipeline_size,
            }

            # HiringMotionSelector
            candidate["skill_results"]["hiring_motion"] = self.hiring_motion_selector.process(
                candidate_tier=candidate_tier,
                urgency_days=time_to_fill_goal_days,
                budget_dollars=100000,
                seniority=seniority,
                candidate=candidate, enriched_profile=enriched_profile, context=context,
            )

            # MarketIntelligenceScout
            candidate["skill_results"]["market_intelligence"] = self.market_intelligence_scout.process(
                role_title=role_title,
                seniority=seniority,
                geography=geography,
                candidate=candidate, enriched_profile=enriched_profile, context=context,
            )

            # InterviewGatePredictor
            candidate["skill_results"]["interview_gates"] = self.interview_gate_predictor.process(
                candidate_signals={
                    "active_github": 0.8 if candidate.get("github_handle") else 0.0,
                    "frontier_lab_experience": 0.9 if str(candidate.get("company", "")).lower() in self._FRONTIER_LABS else 0.0,
                    "warm_intro_path": 0.7 if candidate.get("linkedin_url") else 0.0,
                },
                role_requirements=["frontier_experience_required"] if candidate_tier in ["TIER_1", "STRONG"] else [],
                past_outcomes=[],
                candidate=candidate, enriched_profile=enriched_profile, context=context,
            )

            # HiringManagerFeedbackLoop (stores feedback template, not outcome)
            candidate["skill_results"]["feedback_loop"] = {
                "feedback_template": "Assess candidate after interview",
                "signal_tracking": True,
            }

            # OfferDynamicsCalculator
            market_intel = candidate["skill_results"]["market_intelligence"]
            candidate["skill_results"]["offer_dynamics"] = self.offer_dynamics_calculator.process(
                candidate_tier=candidate_tier,
                market_rate_min=market_intel["market_rate"]["min"],
                market_rate_max=market_intel["market_rate"]["max"],
                role_criticality=0.8 if candidate_tier in ["TIER_1", "STRONG"] else 0.5,
                interview_pass_probability=candidate["skill_results"]["interview_gates"]["overall_pass_probability"],
                candidate=candidate, enriched_profile=enriched_profile, context=context,
            )

            # HiringVelocityAccelerator
            candidate["skill_results"]["velocity_acceleration"] = self.hiring_velocity_accelerator.process(
                pipeline_stage="interview" if candidate_tier in ["TIER_1", "STRONG"] else "prospect",
                time_to_fill_goal_days=time_to_fill_goal_days,
                current_pipeline_size=current_pipeline_size,
                role=role_title,
                candidate=candidate, enriched_profile=enriched_profile, context=context,
            )

    def _apply_skills_to_cohort(self, candidates: List[Dict], roles: str = "staff-ml-engineer",
                                 past_hires: Optional[List[Dict]] = None) -> Dict[str, Any]:
        """Apply BatchCohortAnalyzer to the entire cohort."""
        return self.batch_cohort_analyzer.process(
            candidates=candidates,
            roles=roles,
            past_hires=past_hires or []
        )

    # ---------------------------------------------------------- pipelines

    def run_pipeline(self, candidates: List[Dict], search_strategy: str, signal_hierarchy: str,
                      use_evidence_cache: bool = True, role_family: Optional[str] = None) -> Dict:
        """Single-role pipeline: batch-rank -> early exit check -> evidence
        gather for the survivors only -> outreach variants + narratives.

        Evidence is gathered AFTER ranking, for the ranked top 10 (the exact
        slice step_2/step_3 operate on) — not for the first N of the raw
        input list. Gathering before ranking would key the evidence cache
        off the wrong candidates whenever ranking reorders or drops anyone,
        leaving step_2/step_3 with silent cache misses for real survivors.

        When role_family is given: the signal hierarchy stored in MCP for
        that role family (if any decisions have been recorded for it yet)
        is used in place of the caller-supplied `signal_hierarchy` string,
        and the run's own decisions are written back to MCP at the end —
        see _record_outcomes.
        """
        print("\n=== HERMES V2.0 PIPELINE ===")

        if role_family:
            stored_hierarchy = self.mcp.get_signal_hierarchy(role_family)
            if stored_hierarchy["sample_size"] > 0:
                print(f"Step 0: Loaded signal hierarchy for role_family='{role_family}' from MCP "
                      f"(sample_size={stored_hierarchy['sample_size']}, confidence={stored_hierarchy['confidence']}, "
                      f"signals={[s['signal_name'] for s in stored_hierarchy['signals']]})")
                signal_hierarchy = json.dumps(stored_hierarchy)
            else:
                print(f"Step 0: No signal hierarchy stored yet for role_family='{role_family}' — using caller-supplied hierarchy.")

        ranked = self.step_1_batch_runner(candidates, search_strategy, signal_hierarchy)

        tier_1_count = sum(1 for c in ranked[:5] if c.get("tier") == "TIER_1")
        if tier_1_count >= 5:
            early_profiles = self._enrich_and_cache(ranked[:5]) if use_evidence_cache else {}
            self._apply_skills_to_candidates(ranked[:5], role_title=role_family or "staff-ml-engineer",
                                              current_pipeline_size=len(candidates), enriched_profiles=early_profiles)
            self._apply_skills_to_cohort(ranked[:5], roles=role_family or "staff-ml-engineer", past_hires=[])
            print("Early exit triggered: Top 5 all TIER_1")
            if role_family:
                self._record_outcomes(ranked[:5], candidates, role_family)
            return {"early_exit": True, "candidates": ranked[:5]}

        evidence_cache: Dict[str, str] = {}
        enriched_profiles: Dict[str, Dict] = {}
        if use_evidence_cache:
            print("Step 0: Enriching top-ranked candidates once (cached, reused by every skill below)...")
            enriched_profiles = self._enrich_and_cache(ranked[:10])
            evidence_cache = {name: json.dumps(profile) for name, profile in enriched_profiles.items()}

        self._apply_skills_to_candidates(ranked, role_title=role_family or "staff-ml-engineer",
                                          current_pipeline_size=len(candidates), enriched_profiles=enriched_profiles)
        cohort_analysis = self._apply_skills_to_cohort(ranked, roles=role_family or "staff-ml-engineer", past_hires=[])

        variants = self.step_2_channel_variants(ranked, evidence_cache)
        narratives = self.step_3_narratives(ranked, evidence_cache)

        if role_family:
            self._record_outcomes(ranked, candidates, role_family)

        return {
            "early_exit": False,
            "candidates": ranked,
            "variants": variants,
            "narratives": narratives,
            "cohort_analysis": cohort_analysis,
        }

    def run_pipeline_multi_role(self, candidates: List[Dict], roles: List[str],
                                 search_strategy: str, signal_hierarchy: str,
                                 past_hires_by_role: Optional[Dict[str, List[Dict]]] = None,
                                 past_rejects_by_role: Optional[Dict[str, List[Dict]]] = None) -> Dict:
        """Process the same candidate pool against multiple roles: one
        evidence-gathering pass, N scoring passes.

        signal_hierarchy_builder only runs for a role when real hire/reject
        history is supplied for it — calling it with two empty lists on every
        role, every run (as originally specced) burns an Opus call to "learn"
        from nothing and returns {"signals": []} every time. Roles without
        history fall back to the caller-supplied signal_hierarchy string.
        """
        past_hires_by_role = past_hires_by_role or {}
        past_rejects_by_role = past_rejects_by_role or {}

        print(f"\n=== HERMES V2.0 MULTI-ROLE PIPELINE ({len(roles)} roles) ===")

        ranked = self.step_1_batch_runner(candidates, search_strategy, signal_hierarchy)

        print("Step 0: Enriching once for all roles (top-ranked candidates, cached)...")
        enriched_profiles = self._enrich_and_cache(ranked[:30])
        evidence_cache: Dict[str, str] = {name: json.dumps(profile) for name, profile in enriched_profiles.items()}

        results_by_role: Dict[str, List[Dict]] = {}

        for role in roles:
            print(f"\nScoring for role: {role}")

            hires = past_hires_by_role.get(role, [])
            rejects = past_rejects_by_role.get(role, [])
            if hires or rejects:
                role_hierarchy = self.signal_hierarchy_builder(hires, rejects)
            else:
                role_hierarchy = {"predictive_signals": [], "weak_signals": [], "risk_signals": [], "source": "fallback_default_hierarchy"}

            scored = []
            for candidate in ranked[:30]:
                name = candidate.get("name")
                cached_ev = evidence_cache.get(name, "")

                system_prompt = f"""{SKILL_AUTONOMOUS_BATCH_RUNNER}

---
TASK: Score this candidate against the "{role}" role using the cached evidence and this signal hierarchy: {json.dumps(role_hierarchy)}

Respond with ONLY this JSON object, no analysis or commentary: {{"name": "...", "score": X, "tier": "TIER_1|STRONG|HM_SCREEN|PASS"}}"""
                user_input = f"Candidate: {name}\n\nScore for {role}."

                result = self.call_claude_routed(
                    system_prompt, user_input, f"step_score_{role}",
                    reasoning_complexity="MEDIUM", cache_evidence=cached_ev,
                )
                scored.append(_parse_json(result, fallback={"name": name, "score": 0, "tier": "PASS"}))

            results_by_role[role] = scored

        return results_by_role
