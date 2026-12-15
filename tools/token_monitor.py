#!/usr/bin/env python3
"""Per-turn token monitor for Claude Code session transcripts.

Each assistant message is counted once (streamed records share a message id).

Metrics:
  new      = input + cache_creation + output   (what this turn adds; default)
  context  = input + cache_creation + cache_read (everything the model read)

When a turn is at or over the threshold (default 24,000 new tokens), the
monitor writes a transition prompt to handoff/transition_prompt.md and
prints a reminder.

Modes:
  python3 tools/token_monitor.py                       # table for newest transcript
  python3 tools/token_monitor.py --last 10
  python3 tools/token_monitor.py --metric context
  python3 tools/token_monitor.py --hook                # Stop hook: reads JSON on stdin
"""

import argparse
import glob
import json
import os
import subprocess
import sys
from datetime import datetime

DEFAULT_THRESHOLD = 24000
SECOND_THRESHOLD = 40000
TRANSCRIPT_ROOT = os.path.expanduser("~/.claude/projects")
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HANDOFF_PATH = os.path.join(REPO_ROOT, "handoff", "transition_prompt.md")


def newest_transcript(repo_path):
    folder = os.path.join(TRANSCRIPT_ROOT, repo_path.replace("/", "-"))
    files = glob.glob(os.path.join(folder, "*.jsonl"))
    return max(files, key=os.path.getmtime) if files else None


def read_records(path):
    """Yield parsed JSON records, skipping bad lines."""
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def read_turns(path):
    """Return [(message_id, usage)] in order, one entry per assistant message."""
    last_usage, order = {}, []
    for rec in read_records(path):
        msg = rec.get("message")
        if not isinstance(msg, dict) or not msg.get("usage"):
            continue
        mid = msg.get("id") or rec.get("uuid") or str(len(order))
        if mid not in last_usage:
            order.append(mid)
        last_usage[mid] = msg["usage"]
    return [(mid, last_usage[mid]) for mid in order]


def turn_value(usage, metric):
    inp = usage.get("input_tokens", 0) or 0
    cc = usage.get("cache_creation_input_tokens", 0) or 0
    cr = usage.get("cache_read_input_tokens", 0) or 0
    out = usage.get("output_tokens", 0) or 0
    if metric == "context":
        return inp + cc + cr
    return inp + cc + out


def recent_user_requests(path, count=3):
    """Last few plain-text user messages, trimmed, oldest first."""
    asks = []
    for rec in read_records(path):
        if rec.get("type") != "user":
            continue
        content = (rec.get("message") or {}).get("content")
        text = ""
        if isinstance(content, str):
            text = content
        elif isinstance(content, list):
            text = " ".join(
                part.get("text", "") for part in content
                if isinstance(part, dict) and part.get("type") == "text"
            )
        text = text.strip()
        if text and not text.startswith("<") and "Stop hook feedback" not in text:
            asks.append(text)
    return [a if len(a) <= 400 else a[:400] + "..." for a in asks[-count:]]


def git_status_lines():
    try:
        out = subprocess.run(
            ["git", "-C", REPO_ROOT, "status", "--short"],
            capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        return out.splitlines()
    except (OSError, subprocess.SubprocessError):
        return []


def write_transition_prompt(path, turn_no, value, metric, threshold):
    asks = recent_user_requests(path)
    changed = git_status_lines()
    lines = [
        "# Transition prompt",
        "",
        f"Written {datetime.now().isoformat(timespec='seconds')} at turn {turn_no} "
        f"({value:,} {metric} tokens, threshold {threshold:,}).",
        "",
        "Paste everything below into a new chat to continue this work.",
        "",
        "## Goal",
        "Continue the work from the previous chat in `recruiting-flywheel`.",
        "",
        "## Recent requests from the previous chat",
    ]
    lines += [f"- {a}" for a in asks] or ["- (none found)"]
    lines += ["", "## Uncommitted changes in the repo"]
    lines += [f"- `{c}`" for c in changed] or ["- none"]
    lines += [
        "",
        "## Next step",
        "Before starting, read the files listed above. Then state the current goal, "
        "what is done, and what is still open. Ask me to confirm before making changes.",
        "",
    ]
    os.makedirs(os.path.dirname(HANDOFF_PATH), exist_ok=True)
    with open(HANDOFF_PATH, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def run_table(args):
    path = args.transcript or newest_transcript(args.repo)
    if not path or not os.path.exists(path):
        print("No transcript found. Pass a path, or run inside the repo.", file=sys.stderr)
        return 1
    turns = read_turns(path)
    if not turns:
        print(f"No usage records in {path}")
        return 0
    shown = turns[-args.last:] if args.last else turns
    offset = len(turns) - len(shown)
    print(f"Transcript: {path}")
    print(f"Metric: {args.metric}   threshold: {args.threshold:,}   turns: {len(turns)}\n")
    print(f"{'#':>4}  {'value':>10}  {'output':>8}  flag")
    flagged = 0
    for i, (_, usage) in enumerate(shown, start=offset + 1):
        value = turn_value(usage, args.metric)
        out = usage.get("output_tokens", 0) or 0
        flag = "OVER" if value >= args.threshold else ""
        flagged += bool(flag)
        print(f"{i:>4}  {value:>10,}  {out:>8,}  {flag}")
    print(f"\nFlagged turns: {flagged}")
    return 0


REMINDER_STATE_PATH = os.path.join(REPO_ROOT, "handoff", "reminders.json")


def load_reminder_state():
    try:
        with open(REMINDER_STATE_PATH, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, json.JSONDecodeError):
        return {}


def save_reminder_state(state):
    os.makedirs(os.path.dirname(REMINDER_STATE_PATH), exist_ok=True)
    with open(REMINDER_STATE_PATH, "w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2)


def run_hook(args):
    """Stop hook. One reminder per chat at the first limit, and a second at the higher limit."""
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    path = payload.get("transcript_path")
    session_id = payload.get("session_id") or os.path.basename(path or "")
    if not path or not os.path.exists(path):
        return 0
    turns = read_turns(path)
    if not turns:
        return 0
    value = turn_value(turns[-1][1], args.metric)
    if value < args.threshold:
        return 0

    # Level 2 applies at the higher limit. Each chat gets each level at most once.
    level = 2 if value >= args.second else 1
    state = load_reminder_state()
    if state.get(session_id, 0) >= level:
        return 0
    state[session_id] = level
    save_reminder_state(state)

    limit = args.second if level == 2 else args.threshold
    write_transition_prompt(path, len(turns), value, args.metric, limit)
    message = (
        f"This chat is long: the last turn used {value:,} {args.metric} tokens "
        f"(limit {limit:,}). Consider starting a new chat. "
        f"A transition prompt is ready at {HANDOFF_PATH}."
    )
    print(json.dumps({"systemMessage": message}))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("transcript", nargs="?", help="Path to a session .jsonl file")
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    parser.add_argument("--second", type=int, default=SECOND_THRESHOLD, help="Second, higher reminder level")
    parser.add_argument("--metric", choices=["new", "context"], default="new")
    parser.add_argument("--last", type=int, default=0, help="Show only the last N turns")
    parser.add_argument("--repo", default=REPO_ROOT, help="Repo path used to find the newest transcript")
    parser.add_argument("--hook", action="store_true", help="Run as a Stop hook (reads JSON on stdin)")
    args = parser.parse_args()
    return run_hook(args) if args.hook else run_table(args)


if __name__ == "__main__":
    sys.exit(main())
