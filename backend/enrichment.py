"""
Candidate enrichment with caching — Hermes V2.0.

Old design: every one of the 12 recruiting-flywheel skills called Claude
inline per candidate. New design: CandidateEnricher calls Claude ONCE per
unique candidate to gather the full evidence base, EnrichmentCache persists
it to backend/data/enrichment_cache.json, and every skill reads the cached
profile afterward as free, local business logic — no repeat API calls for
a candidate already seen.
"""

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Dict, Optional

import anthropic
from dotenv import load_dotenv

load_dotenv()

# Same model ID verified against the live key 2026-08-10 (see
# hermes_v2_orchestrator.py) — deep enrichment is a MEDIUM/HIGH reasoning
# task, so this defaults to Sonnet rather than Haiku.
SONNET = "claude-sonnet-4-6"

_CACHE_PATH = Path(__file__).parent / "data" / "enrichment_cache.json"

_FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)
_BRACE_RE = re.compile(r"(\{.*\})", re.DOTALL)

_FALLBACK_PROFILE = {
    "trajectory": "",
    "background": "",
    "signals": {"research_evidence": [], "tier_indicators": []},
    "market_fit": {"market_signals": "", "notes": ""},
    "risk_flags": [],
    "parse_error": True,
}


def _parse_json(text: str, fallback: Dict) -> Dict:
    """Extract a JSON object from a Claude response: direct parse -> first
    fenced ```json block -> brace-matched substring. Same extraction order
    as hermes_v2_orchestrator._parse_json, duplicated (not imported) so
    this module has no dependency on the orchestrator that uses it."""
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

    return dict(fallback)


class EnrichmentCache:
    """JSON file-based cache of enriched candidate profiles, keyed on a
    hash of (name, company, title) so a repeat candidate auto-caches."""

    def __init__(self, cache_path: Optional[Path] = None):
        self.cache_path = cache_path or _CACHE_PATH
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self._data: Dict[str, Dict] = self._load()

    def _load(self) -> Dict[str, Dict]:
        if not self.cache_path.exists():
            return {}
        return json.loads(self.cache_path.read_text())

    @staticmethod
    def make_key(name: str, company: str, title: str) -> str:
        raw = "|".join(
            (name or "").strip().lower().split()
        ) + "|" + "|".join(
            [(company or "").strip().lower(), (title or "").strip().lower()]
        )
        return hashlib.sha256(raw.encode()).hexdigest()

    def get(self, candidate_key: str) -> Optional[Dict]:
        return self._data.get(candidate_key)

    def set(self, candidate_key: str, enriched_profile: Dict) -> None:
        self._data[candidate_key] = enriched_profile
        tmp_path = self.cache_path.with_suffix(".json.tmp")
        tmp_path.write_text(json.dumps(self._data, indent=2))
        tmp_path.replace(self.cache_path)


class CandidateEnricher:
    """Calls Claude ONCE per unique candidate to gather deep evidence
    (background, career trajectory, research evidence, market signals,
    tier indicators, risk flags) and caches the result via EnrichmentCache.
    Everything the 12 skills need to make decisions lives in this one
    cached call instead of being re-derived per skill, per candidate."""

    def __init__(self, api_key: Optional[str] = None, cache_store: Optional[EnrichmentCache] = None):
        self.client = anthropic.Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))
        self.cache = cache_store or EnrichmentCache()

    def enrich(self, candidate: Dict) -> Dict:
        name = candidate.get("name", "")
        company = candidate.get("company", "")
        title = candidate.get("title", "")
        key = self.cache.make_key(name, company, title)

        cached = self.cache.get(key)
        if cached is not None:
            return cached

        profile = self._call_claude(candidate)
        self.cache.set(key, profile)
        return profile

    def _call_claude(self, candidate: Dict) -> Dict:
        system_prompt = (
            "You are a technical recruiting analyst doing deep candidate enrichment. "
            "Given a candidate's public profile signals, produce the full evidence base "
            "every downstream scoring, narrative, and outreach skill will read from — "
            "this is the ONLY enrichment pass this candidate gets. Ground every claim in "
            "the signals provided; if something is genuinely unknown, say so explicitly "
            "in that field rather than guessing or inventing a fact."
        )
        user_input = (
            f"Candidate: {candidate.get('name')}\n"
            f"Title: {candidate.get('title')}\n"
            f"Company: {candidate.get('company')}\n"
            f"GitHub handle: {candidate.get('github_handle')}\n"
            f"LinkedIn URL: {candidate.get('linkedin_url')}\n\n"
            "Return ONLY this JSON object — no analysis, no markdown, no commentary "
            "before or after it:\n"
            "{\n"
            '  "trajectory": "career trajectory narrative — roles, progression, direction",\n'
            '  "background": "education, prior orgs, domain depth",\n'
            '  "signals": {\n'
            '    "research_evidence": ["papers, patents, talks, open-source contributions"],\n'
            '    "tier_indicators": ["concrete evidence-based signals, e.g. frontier_lab_experience, active_github"]\n'
            "  },\n"
            '  "market_fit": {\n'
            '    "market_signals": "scarcity/demand read for this profile",\n'
            '    "notes": "role/geography fit notes"\n'
            "  },\n"
            '  "risk_flags": ["any evidence-based risk, e.g. short tenure pattern, employment gap"]\n'
            "}"
        )

        response = self.client.messages.create(
            model=SONNET,
            max_tokens=3000,
            system=system_prompt,
            messages=[{"role": "user", "content": user_input}],
        )

        profile = _parse_json(response.content[0].text, fallback=_FALLBACK_PROFILE)
        profile["name"] = candidate.get("name")
        return profile
