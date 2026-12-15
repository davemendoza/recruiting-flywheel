#!/usr/bin/env python3
"""Per-turn token monitor for Claude Code session transcripts.

Reads a session .jsonl transcript, counts each assistant message once
(streamed records share a message id), and reports for each turn:

  context  = input + cache_creation + cache_read  (what the model read)
  output   = output tokens generated

Turns whose context is at or above the threshold are flagged. The default
threshold is 24,000, the point where a restart is suggested.

Usage:
  python3 tools/token_monitor.py                     # newest transcript for this repo
  python3 tools/token_monitor.py path/to/session.jsonl
  python3 tools/token_monitor.py --threshold 20000
  python3 tools/token_monitor.py --last 10           # only the last 10 turns
"""

import argparse
import glob
import json
import os
import sys

DEFAULT_THRESHOLD = 24000
TRANSCRIPT_DIR = os.path.expanduser("~/.claude/projects")


def project_transcript_dir(repo_path):
    # Claude Code stores transcripts under the repo path with "/" replaced by "-".
    key = repo_path.replace("/", "-")
    return os.path.join(TRANSCRIPT_DIR, key)


def newest_transcript(repo_path):
    folder = project_transcript_dir(repo_path)
    files = glob.glob(os.path.join(folder, "*.jsonl"))
    if not files:
        return None
    return max(files, key=os.path.getmtime)


def read_turns(path):
    """Return a list of (message_id, usage dict) in order, one per assistant message."""
    last_usage = {}
    order = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            msg = rec.get("message")
            if not isinstance(msg, dict) or not msg.get("usage"):
                continue
            mid = msg.get("id") or rec.get("uuid") or str(len(order))
            if mid not in last_usage:
                order.append(mid)
            # Streamed records repeat the same message; keep the final (largest) usage.
            last_usage[mid] = msg["usage"]
    return [(mid, last_usage[mid]) for mid in order]


def summarize(usage):
    inp = usage.get("input_tokens", 0) or 0
    cc = usage.get("cache_creation_input_tokens", 0) or 0
    cr = usage.get("cache_read_input_tokens", 0) or 0
    out = usage.get("output_tokens", 0) or 0
    return inp + cc + cr, out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("transcript", nargs="?", help="Path to a session .jsonl file")
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    parser.add_argument("--last", type=int, default=0, help="Show only the last N turns")
    parser.add_argument("--repo", default=os.getcwd(), help="Repo path used to find the newest transcript")
    args = parser.parse_args()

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
    print(f"Turns: {len(turns)}   threshold: {args.threshold:,} context tokens\n")
    print(f"{'#':>4}  {'context':>10}  {'output':>8}  flag")
    flagged = 0
    for i, (_, usage) in enumerate(shown, start=offset + 1):
        ctx, out = summarize(usage)
        flag = "RESTART SOON" if ctx >= args.threshold else ""
        if flag:
            flagged += 1
        print(f"{i:>4}  {ctx:>10,}  {out:>8,}  {flag}")

    last_ctx, _ = summarize(turns[-1][1])
    print(f"\nFlagged turns: {flagged}")
    if last_ctx >= args.threshold:
        print("Latest turn is over the threshold. Write a handoff note and start a new session.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
