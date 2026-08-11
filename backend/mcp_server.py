"""
Recruiting Flywheel MCP server — persistent-state subset.

Implements the 4 tools from mcp_server.md that back durable state (the rest —
predict_interview_outcomes, score_candidate, get_market_intelligence,
generate_feedback_form, batch_score_candidates, get_hiring_metrics — either
need an LLM/external call or aren't state-backed, so they're out of scope
here by design, not an oversight):

  get_signal_hierarchy(role_family)      -> stored hierarchy for a role family
  record_hiring_decision(...)            -> logs a decision, updates the hierarchy
  get_playbook(role_family)              -> stored playbook for a role family
  update_playbook(...)                   -> merges new learnings into it

Storage: three flat JSON files under backend/data/, one dict per file keyed
by role_family. No DB, no network calls, no anthropic client — this file
only reads and writes its own JSON. Atomic writes (tmp file + os.replace)
so a crash mid-write can't corrupt state, same pattern used elsewhere in
this project's persistence code.

Not implemented: the stdio/HTTP MCP transport described in mcp_server.md's
"Installation" / "Connection in Claude" sections (that needs the `mcp` and
`flask` packages and a protocol loop). This file exposes the same tools as
a plain importable class instead, which is what hermes_v2_orchestrator.py
actually needs — wrap it in a transport later if an external MCP client
ever needs to reach it out-of-process.

Privacy note (per mcp_server.md's own "Privacy & Security" section — no
candidate PII in signals, feedback data anonymized): candidate_name is kept
in the raw hiring_decisions.json log (it's the audit trail), but never
written into a signal's aggregated fields in signal_hierarchies.json.
"""

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DATA_DIR = Path(__file__).parent / "data"

SIGNAL_HIERARCHIES_FILE = "signal_hierarchies.json"
PLAYBOOKS_FILE = "playbooks.json"
HIRING_DECISIONS_FILE = "hiring_decisions.json"

# Arbitrary calibration constant for the demo confidence heuristic below —
# not a statistical model, just "confidence climbs toward 1.0 as sample_size
# grows, hits ~1.0 around 20 recorded decisions."
_CONFIDENCE_SATURATION_N = 20


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _empty_hierarchy(role_family: str) -> Dict[str, Any]:
    return {
        "role_family": role_family,
        "updated_at": None,
        "sample_size": 0,
        "confidence": 0.0,
        "signals": [],
        "weak_signals": [],
        "risk_signals": [],
    }


def _empty_playbook(role_family: str) -> Dict[str, Any]:
    return {
        "role_family": role_family,
        "updated_at": None,
        "what_worked": [],
        "what_didnt": [],
        "signals_to_prioritize": [],
        "offers_accepted": 0,
        "offers_rejected": 0,
    }


class RecruitingFlywheelMCP:
    """Persistent-state tools for the recruiting flywheel, backed by JSON files."""

    def __init__(self, data_dir: Optional[Path] = None):
        self.data_dir = Path(data_dir) if data_dir else DATA_DIR
        self.data_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------- storage

    def _path(self, filename: str) -> Path:
        return self.data_dir / filename

    def _load(self, filename: str) -> Dict[str, Any]:
        path = self._path(filename)
        if not path.exists():
            return {}
        with open(path, "r") as f:
            return json.load(f)

    def _save(self, filename: str, data: Dict[str, Any]) -> None:
        path = self._path(filename)
        tmp = path.with_suffix(path.suffix + ".tmp")
        with open(tmp, "w") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp, path)

    # ------------------------------------------------------ signal hierarchy

    def get_signal_hierarchy(self, role_family: str) -> Dict[str, Any]:
        """Tool 1: retrieve learned signals for a role family. Returns an
        empty/zero-confidence hierarchy (never None) if none is stored yet."""
        hierarchies = self._load(SIGNAL_HIERARCHIES_FILE)
        return hierarchies.get(role_family, _empty_hierarchy(role_family))

    def _apply_decision_to_hierarchy(self, role_family: str, decision: str,
                                      signals_present: List[str]) -> None:
        hierarchies = self._load(SIGNAL_HIERARCHIES_FILE)
        hierarchy = hierarchies.get(role_family, _empty_hierarchy(role_family))

        hierarchy["sample_size"] = hierarchy.get("sample_size", 0) + 1
        hierarchy["confidence"] = round(
            min(1.0, hierarchy["sample_size"] / _CONFIDENCE_SATURATION_N), 2
        )
        hierarchy["updated_at"] = _now_iso()

        signals_by_name = {s["signal_name"]: s for s in hierarchy.get("signals", [])}
        for signal_name in signals_present:
            signal = signals_by_name.get(signal_name)
            if signal is None:
                signal = {
                    "signal_name": signal_name,
                    "predictive_power": 0.0,
                    "success_rate": 0.0,
                    "failure_rate": 0.0,
                    "sample_count": 0,
                    "hire_count": 0,  # raw counter; not in the formal schema, used to recompute rates
                }
                signals_by_name[signal_name] = signal

            signal["sample_count"] += 1
            if decision == "hire":
                signal["hire_count"] += 1
            signal["success_rate"] = round(signal["hire_count"] / signal["sample_count"], 3)
            signal["failure_rate"] = round(1.0 - signal["success_rate"], 3)
            # predictive_power: how far this signal's success rate sits from
            # a coin flip, scaled by how much data backs it — a simple proxy,
            # not a real statistical estimator.
            signal["predictive_power"] = round(
                abs(signal["success_rate"] - 0.5) * 2 * min(1.0, signal["sample_count"] / 10), 3
            )

        hierarchy["signals"] = list(signals_by_name.values())
        hierarchies[role_family] = hierarchy
        self._save(SIGNAL_HIERARCHIES_FILE, hierarchies)

    # ------------------------------------------------------ hiring decisions

    def record_hiring_decision(self, candidate_name: str, role_family: str, decision: str,
                                reason: str = "", signals_present: Optional[List[str]] = None,
                                prediction_accuracy: Optional[str] = None) -> Dict[str, Any]:
        """Tool 2: log a hiring decision and fold it into the role family's
        signal hierarchy. `decision` must be "hire" or "reject"."""
        if decision not in ("hire", "reject"):
            raise ValueError(f"decision must be 'hire' or 'reject', got {decision!r}")
        signals_present = signals_present or []

        decisions = self._load(HIRING_DECISIONS_FILE)
        role_decisions = decisions.setdefault(role_family, [])
        record = {
            "decision_id": str(uuid.uuid4()),
            "candidate_name": candidate_name,
            "role_family": role_family,
            "decision": decision,
            "reason": reason,
            "signals_present": signals_present,
            "prediction_accuracy": prediction_accuracy,
            "recorded_at": _now_iso(),
        }
        role_decisions.append(record)
        self._save(HIRING_DECISIONS_FILE, decisions)

        self._apply_decision_to_hierarchy(role_family, decision, signals_present)

        updated_hierarchy = self.get_signal_hierarchy(role_family)
        return {
            "recorded": True,
            "decision_id": record["decision_id"],
            "signal_hierarchy_sample_size": updated_hierarchy["sample_size"],
        }

    # ------------------------------------------------------------ playbooks

    def get_playbook(self, role_family: str) -> Dict[str, Any]:
        """Tool 3: retrieve strategies that worked for a role family."""
        playbooks = self._load(PLAYBOOKS_FILE)
        return playbooks.get(role_family, _empty_playbook(role_family))

    def update_playbook(self, role_family: str, what_worked: Optional[List[str]] = None,
                         what_didnt: Optional[List[str]] = None,
                         signals_to_prioritize: Optional[List[str]] = None,
                         offers_accepted: int = 0, offers_rejected: int = 0) -> Dict[str, Any]:
        """Tool 4: merge new learnings from a hiring cycle into the stored
        playbook. Lists are unioned (order-preserving, deduped); offer
        counts accumulate."""
        playbooks = self._load(PLAYBOOKS_FILE)
        playbook = playbooks.get(role_family, _empty_playbook(role_family))

        def _union(existing: List[str], new: Optional[List[str]]) -> List[str]:
            merged = list(existing)
            for item in new or []:
                if item not in merged:
                    merged.append(item)
            return merged

        playbook["what_worked"] = _union(playbook["what_worked"], what_worked)
        playbook["what_didnt"] = _union(playbook["what_didnt"], what_didnt)
        playbook["signals_to_prioritize"] = _union(playbook["signals_to_prioritize"], signals_to_prioritize)
        playbook["offers_accepted"] = playbook.get("offers_accepted", 0) + offers_accepted
        playbook["offers_rejected"] = playbook.get("offers_rejected", 0) + offers_rejected
        playbook["updated_at"] = _now_iso()

        playbooks[role_family] = playbook
        self._save(PLAYBOOKS_FILE, playbooks)
        return playbook


if __name__ == "__main__":
    # Manual smoke test / inspection CLI — not the MCP stdio transport.
    # Usage: python backend/mcp_server.py get_signal_hierarchy staff-ml-engineer
    import sys

    if len(sys.argv) < 3:
        print("Usage: python backend/mcp_server.py <get_signal_hierarchy|get_playbook> <role_family>")
        raise SystemExit(1)

    tool, role_family_arg = sys.argv[1], sys.argv[2]
    mcp = RecruitingFlywheelMCP()
    if tool == "get_signal_hierarchy":
        print(json.dumps(mcp.get_signal_hierarchy(role_family_arg), indent=2))
    elif tool == "get_playbook":
        print(json.dumps(mcp.get_playbook(role_family_arg), indent=2))
    else:
        print(f"Unknown tool for CLI inspection: {tool}")
        raise SystemExit(1)
