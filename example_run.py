"""Runs 5 test candidates through the Hermes V2.0 single-role pipeline and
writes real, measured token/cost data to MEASURED_BENCHMARKS.json.

Requires ANTHROPIC_API_KEY in the environment or a .env file in this folder.
"""

import json
from datetime import datetime

from hermes_v2_orchestrator import HermesOrchestrator

TEST_CANDIDATES = [
    {"name": "Alice Chen", "title": "Staff ML Engineer", "company": "Anthropic",
     "github_handle": "alicechen", "linkedin_url": "https://linkedin.com/in/alicechen"},
    {"name": "Bob Smith", "title": "Senior Research Engineer", "company": "OpenAI",
     "github_handle": "bobsmith", "linkedin_url": "https://linkedin.com/in/bobsmith"},
    {"name": "Carol Johnson", "title": "ML Infrastructure Engineer", "company": "Thinking Machines Lab",
     "github_handle": "caroljohnson", "linkedin_url": "https://linkedin.com/in/caroljohnson"},
    {"name": "David Lee", "title": "Applied Scientist", "company": "Meta AI",
     "github_handle": "davidlee", "linkedin_url": "https://linkedin.com/in/davidlee"},
    {"name": "Eve Wilson", "title": "Principal Engineer, LLM Training", "company": "Mistral",
     "github_handle": "evewilson", "linkedin_url": "https://linkedin.com/in/evewilson"},
]

SEARCH_STRATEGY = "Staff/Principal ML engineer, frontier-lab LLM training or inference infra experience preferred."

SIGNAL_HIERARCHY = (
    "1) published papers or patents in ML/systems, "
    "2) active GitHub with real commit history on relevant repos, "
    "3) prior employment at a frontier AI lab, "
    "4) warm-intro path via co-authors or collaborators"
)

ROLE_FAMILY = "staff-ml-engineer"


def main():
    hermes = HermesOrchestrator()

    print("=== HERMES V2.0 BENCHMARK RUN ===")
    print(f"Candidates: {len(TEST_CANDIDATES)}")
    print(f"Default model: {hermes.model} (Haiku/Opus used for routed steps)")

    result = hermes.run_pipeline(TEST_CANDIDATES, SEARCH_STRATEGY, SIGNAL_HIERARCHY, role_family=ROLE_FAMILY)

    benchmarks = {
        "run_date": datetime.utcnow().isoformat(),
        "candidates_in": len(TEST_CANDIDATES),
        "early_exit": result.get("early_exit", False),
        "candidates_out": len(result.get("candidates", [])),
        "total_tokens": hermes.token_logger.total_tokens(),
        "api_calls": hermes.token_logger.call_count(),
        "cache_hit_rate": round(hermes.token_logger.cache_hit_rate(), 3),
        "tokens_by_step": hermes.token_logger.tokens_by_step(),
    }

    with open("MEASURED_BENCHMARKS.json", "w") as f:
        json.dump(benchmarks, f, indent=2)

    print("\n=== RESULTS ===")
    print(json.dumps(benchmarks, indent=2))
    print("\nBenchmarks saved to MEASURED_BENCHMARKS.json")
    print("Full per-call log: token_log.jsonl")

    if not result.get("early_exit"):
        print("\n=== RANKED CANDIDATES ===")
        for c in result.get("candidates", []):
            print(f"  {c.get('name')}: tier={c.get('tier')} score={c.get('score')}")


if __name__ == "__main__":
    main()
