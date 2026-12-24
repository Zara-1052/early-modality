# codex-setup/check_context_reminder.py
"""Exercise Codex reminder registrations with private test state and usage-only fixtures."""

from concurrent.futures import ThreadPoolExecutor
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
from uuid import uuid4


here = Path(__file__).resolve().parent
installed = "--installed" in sys.argv
codex = Path.home() / ".codex"
source = codex if installed else here
hooks = json.loads((source / "hooks.json").read_text())["hooks"]
assert hooks["SessionStart"][0]["matcher"] == "^compact$"
test = here / "checks" / uuid4().hex
test.mkdir(parents=True)
print("Test state:", test)
(test / "config.toml").write_text("model_auto_compact_token_limit = 760000\n")
rollout = test / "usage.jsonl"
script = (codex / "hooks" if installed else here) / "context_reminder.py"
spec = spec_from_file_location("reminder", script)
reminder = module_from_spec(spec)
spec.loader.exec_module(reminder)


def call(name, session="local", transcript=rollout, **fields):
    args = shlex.split(hooks[name][-1]["hooks"][0]["command"])
    assert Path(args[-1]).name == script.name
    if not installed:
        args[-1] = str(script)
    event = dict(hook_event_name=name, session_id=session, transcript_path=str(transcript), **fields)
    process = subprocess.run(args, input=json.dumps(event), text=True, capture_output=True,
                             env=dict(os.environ, CODEX_HOME=str(test)), timeout=5)
    assert not process.returncode and not process.stderr, process.stderr
    if not process.stdout:
        return ""
    output = json.loads(process.stdout)
    assert "decision" not in output and "continue" not in output
    if "hookSpecificOutput" in output:
        assert output["hookSpecificOutput"]["hookEventName"] == name
        assert output["hookSpecificOutput"]["additionalContext"]
    return output["systemMessage"]


def add_usage(count, window=828400, destination=rollout):
    info = dict(model_context_window=window, last_token_usage={"total_tokens": count},
                total_token_usage={"total_tokens": 99000000})
    with destination.open("a") as file:
        print(json.dumps(dict(type="event_msg", payload=dict(type="token_count", info=info))), file=file)


tool = "PostToolUse"
prompt = "UserPromptSubmit"
assert reminder.thresholds(828400, 760000) == (650000, 720000)
add_usage(649999)
assert not call(tool)
add_usage(650000)
with ThreadPoolExecutor(4) as pool:
    replies = list(pool.map(call, [tool, prompt, tool, tool]))
assert sum("Early reminder" in r for r in replies) == 1, replies
add_usage(719999)
assert not call(prompt)
add_usage(720000)
assert "Final reminder" in call(prompt)
assert not call(tool)
assert "Final reminder" in call(tool, "jump")
print("PASS 650K and 720K boundaries, concurrent deduplication, skipped threshold and separate sessions")
with rollout.open("a") as file:
    print(json.dumps({"type": "compacted", "payload": {}}), file=file)
assert "Context compacted" in call("SessionStart", source="compact")
assert not call(tool)
add_usage(10000)
assert not call(prompt)
add_usage(650001)
with rollout.open("a") as file:
    print(json.dumps({"type":"response_item", "payload":"x" * 170000}), file=file)
    file.write('{"type": "event_msg", "payload": {"type":"token_count",')
assert "Early reminder" in call(tool)
assert "readable" in call(tool, "missing", test / "missing.jsonl")
assert not call(tool, "missing", test / "missing.jsonl")
print("PASS recovery, reset, long tool output, incomplete last record, missing transcript notice")

# Read only the usage fields from this thread. The fixtures never contain conversation text.
path = next((codex / "sessions/2026/12/18").glob("*01a28297-ec06-7551-b4f1-39a74da0494c*"))
usage = reminder.latest_usage(path)
assert usage, "No recent token usage"
print("Live transcript (tokens, window, timestamp):", usage)
print("Current thresholds:", reminder.thresholds(usage[1], 760000))
current = call(tool, "current", path)
if usage[0] < reminder.thresholds(usage[1], 760000)[0]:
    assert not current, current
else:
    assert "reminder" in current, current
with path.open() as file:
    for row in file:
        if '"type":"token_count"' not in row or not row.endswith("\n"):
            continue
        record = json.loads(row)
        if record["type"] != "event_msg" or record["payload"]["type"] != "token_count":
            continue
        info = record["payload"].get("info") or {}
        count = (info.get("last_token_usage") or {}).get("total_tokens")
        window = info.get("model_context_window")
        if count and window and count >= reminder.thresholds(window, 760000)[1]:
            historical = test / "historical.jsonl"
            add_usage(count, window, historical)
            result = call(tool, "historical", historical)
            assert "Final reminder" in result, result
            print("PASS historical usage replay:", count, "of", window, result)
            break
    else:
        raise AssertionError("No historical threshold crossing")
