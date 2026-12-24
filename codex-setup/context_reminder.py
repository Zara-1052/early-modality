#!/opt/homebrew/bin/python3
# ~/.codex/hooks/context_reminder.py
"""Advise the active Codex session without blocking a tool or compaction."""

import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
import tomllib


EARLY = """The conversation is approaching automatic compaction. While the context is
available, consider what a fresh session would need to continue this assignment.
For substantial project work, use the existing docs to preserve the objective,
important discoveries, reasons for decisions, unresolved questions and current state.
Respect the current scope and writing permissions. Skip unnecessary paperwork for
ordinary conversations or when the record is current. Continue the assignment."""

FINAL = """Automatic compaction is close. Before another large investigation or tool
result, preserve any important unfinished work within the current permissions.
Use existing project records if appropriate. Include Zara's latest request, what
actually ran, important uncertainty, live jobs and agent assignments, and the next
justified step. Leave open decisions open. Continue normally if the record is sufficient."""

RECOVER = """The conversation just compacted. Recover the current assignment from
the supplied summary, Zara's latest directions and relevant existing project records.
Check what already happened before repeating an action, job, delegation or message.
Recover why the work matters as well as how to continue. Ask only about material
ambiguity. Resume the last justified step within the existing permissions."""


def latest_usage(path):
    """Read complete recent JSONL records backwards, never a cumulative usage total."""
    with path.open("rb") as stream:
        end = stream.seek(0, 2)
        start = max(0, end - 2 * 1024 * 1024)
        carry = b""
        while end > start:
            pos = max(start, end - 65536)
            stream.seek(pos)
            rows = (stream.read(end - pos) + carry).split(b"\n")
            carry = rows.pop(0) if pos else b""
            end = pos
            for row in reversed(rows):
                if b'"token_count"' not in row and b'"compacted"' not in row:
                    continue
                try:
                    record = json.loads(row)
                except json.JSONDecodeError:
                    # A concurrent append may have supplied just part of the final line.
                    continue
                if record.get("type") == "compacted":
                    return None
                if record.get("type") != "event_msg":
                    continue
                payload = record.get("payload", {})
                if payload.get("type") != "token_count" or not payload.get("info"):
                    continue
                info = payload["info"]
                recent = info.get("last_token_usage") or {}
                tokens = recent.get("total_tokens")
                window = info.get("model_context_window")
                if isinstance(tokens, int) and isinstance(window, int) and window > 0:
                    return tokens, window, record.get("timestamp")
    return None


def thresholds(window, limit):
    # 872,000 nominal tokens give this Astra profile an 828,400-token usable window.
    effective = min(limit, round(window * 760_000 / 828_400))
    return round(effective * 65 / 76), round(effective * 72 / 76)


def notice(event, visible, instructions):
    return {"systemMessage": visible, "hookSpecificOutput": {
        "hookEventName": event, "additionalContext": instructions,
    }}


def handle(event, state, home):
    name = event["hook_event_name"]
    if name == "SessionStart":
        if event.get("source") != "compact":
            return
        state.clear()
        return notice(name, "Context compacted. Astra will check where to resume.", RECOVER)

    path = event.get("transcript_path")
    if not path or not Path(path).is_file():
        if not state.get("unavailable"):
            state["unavailable"] = True
            return {"systemMessage": "Context reminders need a readable Codex transcript. Recovery after compaction is still enabled."}
        return
    state.pop("unavailable", None)
    usage = latest_usage(Path(path))
    if not usage:
        return
    tokens, window, timestamp = usage
    with (home / "config.toml").open("rb") as stream:
        limit = tomllib.load(stream).get("model_auto_compact_token_limit", 760_000)
    early, final = thresholds(window, limit)
    stage = 2 if tokens >= final else 1 if tokens >= early else 0
    if stage <= state.get("stage", 0):
        return
    state.update(stage=stage, last_notice=timestamp)
    label = "Early reminder" if stage == 1 else "Final reminder"
    message = f"{label} · {tokens:,} tokens in the last usage report. "
    message += ("Review project continuity while there is room." if stage == 1 else
                "Preserve unfinished work before compaction.")
    return notice(name, message, EARLY if stage == 1 else FINAL)


def main(event):
    if event.get("agent_id") or event.get("subagent_id"):
        return
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    folder = home / "context-reminders"
    folder.mkdir(mode=0o700, exist_ok=True)
    key = hashlib.sha256(event["session_id"].encode()).hexdigest()
    # Multiple tool calls can finish together. Serialize the decision for this session.
    with (folder / f"{key}.json").open("a+", encoding="utf-8") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        stream.seek(0)
        state = json.loads(stream.read() or "{}")
        previous = state.copy()
        output = handle(event, state, home)
        if state != previous:
            stream.seek(0)
            stream.truncate()
            json.dump(state, stream)
            stream.flush()
        if output:
            print(json.dumps(output))


if __name__ == "__main__":
    main(json.load(sys.stdin))
