"""
Seven recruiting workflow skills — pure business logic, no API calls.

Each skill is a class with process(**kwargs) that takes candidate + role data
and returns structured decision/recommendation dicts.
"""

from typing import Any, Dict, List


class HiringMotionSelector:
    """Chooses optimal hiring motion (direct hire, contract, advisor, referral, etc.)
    based on candidate tier, role constraints, and historical success rates."""

    def __init__(self):
        self.motion_success_rates = {
            "direct_hire": {"TIER_1": 0.92, "STRONG": 0.78, "HM_SCREEN": 0.45, "PASS": 0.15},
            "contract_advisor": {"TIER_1": 0.85, "STRONG": 0.70, "HM_SCREEN": 0.40, "PASS": 0.10},
            "referral": {"TIER_1": 0.88, "STRONG": 0.75, "HM_SCREEN": 0.50, "PASS": 0.20},
            "headhunter": {"TIER_1": 0.80, "STRONG": 0.72, "HM_SCREEN": 0.55, "PASS": 0.25},
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        candidate_tier = kwargs.get("candidate_tier", "PASS")
        urgency_days = kwargs.get("urgency_days", 60)
        budget_dollars = kwargs.get("budget_dollars", 50000)
        seniority = kwargs.get("seniority", "mid")

        applicable_motions = []
        for motion, success_by_tier in self.motion_success_rates.items():
            success_rate = success_by_tier.get(candidate_tier, 0.1)
            cost_multiplier = {"direct_hire": 1.0, "contract_advisor": 1.5, "referral": 0.5, "headhunter": 2.0}[motion]
            estimated_cost = 10000 * cost_multiplier

            if estimated_cost <= budget_dollars:
                applicable_motions.append({
                    "motion": motion,
                    "success_rate": success_rate,
                    "estimated_cost": estimated_cost,
                    "speed_score": {"direct_hire": 0.6, "contract_advisor": 0.4, "referral": 0.9, "headhunter": 0.3}[motion],
                })

        if not applicable_motions:
            best_motion = "referral"
            confidence = 0.5
        else:
            sorted_motions = sorted(
                applicable_motions,
                key=lambda m: m["success_rate"] * 0.7 + m["speed_score"] * 0.3,
                reverse=True
            )
            best_motion = sorted_motions[0]["motion"]
            confidence = min(0.95, sorted_motions[0]["success_rate"])

        return {
            "motion": best_motion,
            "confidence": round(confidence, 2),
            "rationale": f"Selected {best_motion} for {candidate_tier} candidate with {urgency_days}-day timeline",
            "risk_factors": ["budget_constraint"] if budget_dollars < 30000 else [],
            "alternative_motions": [m["motion"] for m in applicable_motions[1:3]],
        }


class MarketIntelligenceScout:
    """Gathers market intelligence on role: market rate, talent scarcity, hiring velocity."""

    def __init__(self):
        self.market_data = {
            ("staff-ml-engineer", "senior", "sf"): {"min": 250000, "max": 350000, "scarcity": 0.9, "velocity": 45},
            ("staff-ml-engineer", "mid", "sf"): {"min": 180000, "max": 250000, "scarcity": 0.7, "velocity": 60},
            ("backend-engineer", "senior", "sf"): {"min": 200000, "max": 280000, "scarcity": 0.6, "velocity": 50},
            ("backend-engineer", "mid", "sf"): {"min": 140000, "max": 200000, "scarcity": 0.5, "velocity": 70},
            ("product-manager", "mid", "sf"): {"min": 160000, "max": 240000, "scarcity": 0.8, "velocity": 65},
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        role_title = kwargs.get("role_title", "backend-engineer").lower().replace(" ", "-")
        seniority = kwargs.get("seniority", "mid").lower()
        geography = kwargs.get("geography", "sf").lower()

        key = (role_title, seniority, geography)
        data = self.market_data.get(key)

        if not data:
            data = {"min": 120000, "max": 180000, "scarcity": 0.5, "velocity": 60}

        scarcity = data["scarcity"]
        market_heat = "hot" if scarcity > 0.7 else "warm" if scarcity > 0.4 else "cool"

        return {
            "market_rate": {"min": data["min"], "max": data["max"], "midpoint": (data["min"] + data["max"]) // 2},
            "talent_scarcity_signal": round(scarcity, 2),
            "hiring_velocity_estimate": data["velocity"],
            "market_heat": market_heat,
            "salary_premium_needed": round(0.1 * scarcity, 2),
        }


class InterviewGatePredictor:
    """Predicts candidate's probability of passing each interview gate."""

    def __init__(self):
        self.gate_signal_weights = {
            "phone_screen": {"active_github": 0.2, "frontier_lab_experience": 0.3, "warm_intro_path": 0.5},
            "technical": {"github_quality": 0.4, "papers_published": 0.3, "frontier_lab_experience": 0.3},
            "culture_fit": {"communication_signal": 0.4, "team_fit": 0.4, "growth_mindset": 0.2},
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        candidate_signals = kwargs.get("candidate_signals", {})
        role_requirements = kwargs.get("role_requirements", [])
        past_outcomes = kwargs.get("past_outcomes", [])

        signal_match_score = sum(candidate_signals.values()) / max(len(candidate_signals), 1)

        phone_screen_pass = min(0.95, 0.3 + signal_match_score * 0.5)
        technical_pass = min(0.95, candidate_signals.get("github_quality", 0.3) * 0.8 + 0.15)
        culture_fit_pass = min(0.95, 0.4 + candidate_signals.get("communication_signal", 0.3) * 0.4)
        overall_pass = (phone_screen_pass * 0.3 + technical_pass * 0.4 + culture_fit_pass * 0.3)

        risk_flags = []
        if signal_match_score < 0.3:
            risk_flags.append("weak_signal_match")
        if candidate_signals.get("frontier_lab_experience", 0) < 0.5 and "frontier_experience_required" in role_requirements:
            risk_flags.append("missing_frontier_experience")

        confidence = min(0.95, 0.5 + len(past_outcomes) * 0.05)

        return {
            "phone_screen_pass_probability": round(phone_screen_pass, 2),
            "technical_pass_probability": round(technical_pass, 2),
            "culture_fit_pass_probability": round(culture_fit_pass, 2),
            "overall_pass_probability": round(overall_pass, 2),
            "risk_flags": risk_flags,
            "confidence_score": round(confidence, 2),
        }


class HiringManagerFeedbackLoop:
    """Processes hiring outcome and extracts learnings to update signal weights."""

    def __init__(self):
        self.signal_delta_map = {
            "hired": {
                "active_github": 0.1,
                "frontier_lab_experience": 0.15,
                "warm_intro_path": 0.05,
                "communication_signal": 0.08,
            },
            "declined": {
                "active_github": -0.05,
                "communication_signal": -0.10,
            },
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        candidate_profile = kwargs.get("candidate_profile", {})
        interview_feedback = kwargs.get("interview_feedback", "")
        offer_outcome = kwargs.get("offer_outcome", "declined")

        deltas = self.signal_delta_map.get(offer_outcome, {})
        signal_updates = {}
        for signal_name, delta in deltas.items():
            signal_updates[signal_name] = delta

        confidence_deltas = {}
        if "strong communication" in interview_feedback.lower():
            confidence_deltas["communication_signal"] = 0.1
        if "shipped quickly" in interview_feedback.lower():
            confidence_deltas["execution_velocity"] = 0.15

        learnings = []
        if offer_outcome == "hired":
            learnings.append("Candidate succeeded; signals validated.")
        if offer_outcome == "declined":
            learnings.append("Candidate declined offer; may indicate compensation expectation mismatch.")

        return {
            "signal_updates": signal_updates,
            "confidence_deltas": confidence_deltas,
            "learnings": learnings,
            "outcome": offer_outcome,
        }


class BatchCohortAnalyzer:
    """Analyzes patterns across a batch of candidates."""

    def __init__(self):
        pass

    def process(self, **kwargs) -> Dict[str, Any]:
        candidates = kwargs.get("candidates", [])
        roles = kwargs.get("roles", "")
        past_hires = kwargs.get("past_hires", [])

        cohort_patterns = []
        if len(candidates) > 0:
            avg_tier_score = sum({"TIER_1": 4, "STRONG": 3, "HM_SCREEN": 2, "PASS": 1}.get(
                c.get("tier", "PASS"), 1) for c in candidates) / len(candidates)

            cohort_patterns.append({
                "pattern": "tier_distribution",
                "frequency": round(avg_tier_score / 4, 2),
                "quality": round(avg_tier_score / 4, 2),
            })

            frontier_lab_count = sum(1 for c in candidates if c.get("company", "").lower() in
                                     ["anthropic", "openai", "deepmind", "thinking machines lab"])
            if frontier_lab_count > 0:
                cohort_patterns.append({
                    "pattern": "frontier_lab_density",
                    "frequency": round(frontier_lab_count / len(candidates), 2),
                    "quality": 0.9,
                })

        replacement_pairs = []
        if len(past_hires) >= 2:
            for i, hire in enumerate(past_hires[:-1]):
                next_hire = past_hires[i + 1]
                if hire.get("role") != next_hire.get("role"):
                    replacement_pairs.append({
                        "from_role": hire.get("role", "unknown"),
                        "to_role": next_hire.get("role", "unknown"),
                        "match_score": 0.65,
                    })

        diversity_signals = {
            "frontier_lab_diversity": round(frontier_lab_count / max(len(candidates), 1), 2),
            "seniority_spread": round(0.5 + (len(set(c.get("seniority") for c in candidates)) / 5), 2),
            "background_diversity": 0.6,
        }

        return {
            "cohort_size": len(candidates),
            "cohort_patterns": cohort_patterns,
            "replacement_candidate_pairs": replacement_pairs,
            "diversity_signals": diversity_signals,
            "recommendation": "proceed" if len(candidates) >= 3 else "expand_search",
        }


class HiringVelocityAccelerator:
    """Estimates timeline feasibility and recommends acceleration strategies."""

    def __init__(self):
        self.stage_durations = {
            "prospect": 7,
            "engaged": 10,
            "interview": 14,
            "offer": 5,
            "closing": 7,
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        pipeline_stage = kwargs.get("pipeline_stage", "prospect")
        time_to_fill_goal_days = kwargs.get("time_to_fill_goal_days", 60)
        current_pipeline_size = kwargs.get("current_pipeline_size", 5)
        role = kwargs.get("role", "backend-engineer")

        remaining_stages = ["interview", "offer", "closing"] if pipeline_stage == "interview" else \
                           ["offer", "closing"] if pipeline_stage == "offer" else \
                           ["interview", "offer", "closing"]

        estimated_duration = sum(self.stage_durations.get(s, 10) for s in remaining_stages)

        timeline_feasible = estimated_duration <= time_to_fill_goal_days
        urgency = "high" if estimated_duration > time_to_fill_goal_days else "medium"

        parallel_tracks = []
        if urgency == "high":
            parallel_tracks = ["expand_sourcing", "accelerate_interviews", "parallel_offer_prep"]
        else:
            parallel_tracks = ["standard_interview_cadence", "offer_preparation"]

        bottlenecks = []
        for stage in remaining_stages:
            duration = self.stage_durations.get(stage, 10)
            if duration > 10:
                bottlenecks.append({"stage": stage, "duration_days": duration})

        velocity_score = min(1.0, max(0.1, current_pipeline_size / 10))

        return {
            "recommended_parallel_tracks": parallel_tracks,
            "bottleneck_signals": bottlenecks,
            "velocity_score": round(velocity_score, 2),
            "timeline_feasibility": timeline_feasible,
            "estimated_days_to_fill": estimated_duration,
            "urgency_level": urgency,
        }


class OfferDynamicsCalculator:
    """Calculates optimal offer range and negotiation strategy."""

    def __init__(self):
        self.tier_adjustments = {
            "TIER_1": 1.15,
            "STRONG": 1.05,
            "HM_SCREEN": 0.95,
            "PASS": 0.85,
        }
        self.criticality_adjustments = {
            0.2: 0.95,
            0.4: 1.0,
            0.6: 1.05,
            0.8: 1.15,
            1.0: 1.25,
        }

    def process(self, **kwargs) -> Dict[str, Any]:
        candidate_tier = kwargs.get("candidate_tier", "HM_SCREEN")
        market_rate_min = kwargs.get("market_rate_min", 150000)
        market_rate_max = kwargs.get("market_rate_max", 200000)
        role_criticality = kwargs.get("role_criticality", 0.6)
        interview_pass_probability = kwargs.get("interview_pass_probability", 0.7)

        tier_mult = self.tier_adjustments.get(candidate_tier, 1.0)
        crit_mult = self.criticality_adjustments.get(role_criticality, 1.0)

        adjusted_min = int(market_rate_min * tier_mult * crit_mult)
        adjusted_max = int(market_rate_max * tier_mult * crit_mult)

        acceptance_probability = interview_pass_probability * 0.85

        if acceptance_probability > 0.85:
            negotiation_strategy = "competitive_offer"
            risk_of_counteroffer = 0.3
        elif acceptance_probability > 0.6:
            negotiation_strategy = "market_competitive"
            risk_of_counteroffer = 0.5
        else:
            negotiation_strategy = "premium_offer_needed"
            risk_of_counteroffer = 0.7

        return {
            "offer_range": {"min": adjusted_min, "max": adjusted_max, "midpoint": (adjusted_min + adjusted_max) // 2},
            "negotiation_strategy": negotiation_strategy,
            "acceptance_probability": round(min(0.95, acceptance_probability), 2),
            "risk_of_counteroffer": round(risk_of_counteroffer, 2),
            "recommended_opening_offer": adjusted_min + int(0.3 * (adjusted_max - adjusted_min)),
        }
