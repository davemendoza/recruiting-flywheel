"""
Measures whether prompt caching actually pays off when the SAME candidate
evidence is scored under the SAME model (Sonnet) across multiple roles.

Two paths, same underlying work (rank candidates, gather evidence, score
against a role):
  SHARED   — one run_pipeline_multi_role call: batch-rank once, gather
             evidence once per candidate, score all 3 roles off that one
             cached evidence block per candidate.
  SEPARATE — each role processed as if it were the only role being scored:
             its own batch-rank pass, its own evidence-gather pass, its
             own scoring pass. Nothing shared with the other two roles.

The diff between the two is the only honest savings number — it's not a
theoretical cache-hit-rate claim, it's the same 5 candidates x 3 roles
scored two different ways, with real token counts from both.
"""

import json
from datetime import datetime

from hermes_v2_orchestrator import HermesOrchestrator
from example_run import TEST_CANDIDATES, SEARCH_STRATEGY, SIGNAL_HIERARCHY

ROLES = [
    "Staff ML Engineer — Training Infrastructure",
    "Applied Research Engineer — Post-training",
    "ML Platform / Systems Engineer",
]


def run_shared():
    hermes = HermesOrchestrator()
    hermes.run_pipeline_multi_role(TEST_CANDIDATES, ROLES, SEARCH_STRATEGY, SIGNAL_HIERARCHY)
    return {
        "total_tokens": hermes.token_logger.total_tokens(),
        "api_calls": hermes.token_logger.call_count(),
        "cache_hit_rate": round(hermes.token_logger.cache_hit_rate(), 3),
        "tokens_by_step": hermes.token_logger.tokens_by_step(),
    }


def run_separate_per_role(role):
    """No sharing with the other roles' runs: fresh orchestrator, fresh
    batch-rank, fresh evidence gather (which also naturally prevents any
    accidental cross-run cache hit, since re-generated evidence text won't
    byte-match a previous call's cached prefix)."""
    hermes = HermesOrchestrator()
    ranked = hermes.step_1_batch_runner(TEST_CANDIDATES, SEARCH_STRATEGY, SIGNAL_HIERARCHY)

    evidence_cache = {}
    for candidate in ranked[:30]:
        evidence_cache[candidate.get("name")] = hermes.gather_evidence(candidate)

    for candidate in ranked[:30]:
        name = candidate.get("name")
        cached_ev = evidence_cache.get(name, "")
        system_prompt = (
            f"Score candidate for {role}. Use cached evidence. "
            "Respond with ONLY this JSON object, no analysis or commentary: "
            '{"name": "...", "score": X, "tier": "TIER_1|STRONG|HM_SCREEN|PASS"}'
        )
        user_input = f"Candidate: {name}\n\nScore for {role}."
        hermes.call_claude_routed(
            system_prompt, user_input, f"step_score_{role}",
            reasoning_complexity="MEDIUM", cache_evidence=cached_ev,
        )

    return {
        "total_tokens": hermes.token_logger.total_tokens(),
        "api_calls": hermes.token_logger.call_count(),
        "cache_hit_rate": round(hermes.token_logger.cache_hit_rate(), 3),
    }


def main():
    print("=== SHARED (run_pipeline_multi_role): 1 evidence pass, 3 roles scored off it ===")
    shared_stats = run_shared()
    print(json.dumps(shared_stats, indent=2))

    print("\n=== SEPARATE: each role re-ranks + re-gathers evidence independently ===")
    separate_runs = []
    for role in ROLES:
        print(f"\n-- {role} --")
        stats = run_separate_per_role(role)
        print(json.dumps(stats, indent=2))
        separate_runs.append({"role": role, **stats})

    separate_total_tokens = sum(r["total_tokens"] for r in separate_runs)
    separate_total_calls = sum(r["api_calls"] for r in separate_runs)

    tokens_saved = separate_total_tokens - shared_stats["total_tokens"]
    pct_saved = round(100 * tokens_saved / separate_total_tokens, 1) if separate_total_tokens else 0

    report = {
        "run_date": datetime.utcnow().isoformat(),
        "candidates": len(TEST_CANDIDATES),
        "roles": ROLES,
        "shared_run": shared_stats,
        "separate_runs": separate_runs,
        "separate_total_tokens": separate_total_tokens,
        "separate_total_calls": separate_total_calls,
        "tokens_saved_vs_separate": tokens_saved,
        "pct_saved_vs_separate": pct_saved,
        "note": (
            "tokens_saved conflates two effects: (1) not re-gathering evidence "
            "3x (batch-rank + evidence-gather done once instead of 3x), and "
            "(2) actual prompt-cache reads on the scoring calls. shared_run's "
            "cache_hit_rate isolates effect (2) specifically."
        ),
    }

    with open("MULTIROLE_CACHE_BENCHMARK.json", "w") as f:
        json.dump(report, f, indent=2)

    print("\n=== COMPARISON ===")
    print(f"Shared (1 evidence pass, 3 roles):    {shared_stats['total_tokens']} tokens, {shared_stats['api_calls']} calls, cache_hit_rate={shared_stats['cache_hit_rate']}")
    print(f"Separate (3 independent role passes): {separate_total_tokens} tokens, {separate_total_calls} calls")
    print(f"Tokens saved by sharing: {tokens_saved} ({pct_saved}%)")
    print("\nSaved to MULTIROLE_CACHE_BENCHMARK.json")


if __name__ == "__main__":
    main()
