# codex-setup/check_hooks.py
"""Exercise the configured hook commands with local files and simulated events."""

import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
from uuid import uuid4


here = Path(__file__).resolve().parent
installed = "--installed" in sys.argv
home = Path.home() / ".codex"
config = (home if installed else here) / "hooks.json"
hooks = json.loads(config.read_text())["hooks"]
original = json.loads((home / "backup-before-astra/hooks.json").read_text())["hooks"]
assert set(hooks) == {"PreToolUse", "PostToolUse", "UserPromptSubmit", "SessionStart"}
assert hooks["PreToolUse"] == original["PreToolUse"]
guard = hooks["PreToolUse"][0]["hooks"][0]["command"]
# The strings in the test events are data. Only the existing hook command runs.
for command, deny in [("rm example.txt", True), ("ls examples", False)]:
    event = json.dumps({"tool_input": {"command": command}})
    response = subprocess.run(["/bin/bash", "-c", guard], input=event, text=True,
                              capture_output=True, check=True)
    if deny:
        assert json.loads(response.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
    else:
        assert not response.stdout.strip()
print("PASS original guard decisions and hook list")

folder = here / "checks" / uuid4().hex
folder.mkdir(parents=True)
print("Fixtures", folder)
post = hooks["PostToolUse"][0]
assert post["matcher"] == "^apply_patch$"
runner = shlex.split(post["hooks"][0]["command"])
if not installed:
    runner[-1] = str(here / "lint_edits.py")


def check(files):
    lines = ["*** Begin Patch", "*** Delete File: old.py"]
    for name, content in files.items():
        (folder / name).write_text(content)
        lines.extend([f"*** Add File: {name}", *("+" + line for line in content.splitlines())])
    lines.append("*** End Patch")
    data = {"hook_event_name": "PostToolUse", "tool_name": "apply_patch",
            "tool_input": {"command": "\n".join(lines)}, "cwd": str(folder)}
    reply = subprocess.run(runner, input=json.dumps(data), text=True, capture_output=True)
    if reply.stderr:
        print(reply.stderr)
    reply.check_returncode()
    if not reply.stdout:
        return ""
    return json.loads(reply.stdout)["hookSpecificOutput"]["additionalContext"]


clean = check({"clean.R": "x <- 1\n", "inputs.yml": "test: true\n",
               "valid.sh": "#!/bin/sh\necho ok\n", "valid.py": "x = 1\n"})
assert not clean, clean
print("PASS clean edits are silent")
invalid = {"invalid.R": "x <- )\n", "bad config.yaml": "invalid: [\n",
           "submit.sb": "#!/bin/bash\nif true; then\n", "invalid.py": "if :\n"}
messages = check(invalid)
print(messages)
for filename in invalid:
    assert filename in messages, filename
assert "SyntaxError" in messages and "syntax error" in messages.lower()
assert "there is no package" not in messages and "Skipped" not in messages
assert "invalid.R" in messages and "yaml" in messages
print("PASS multi-file diagnostics")
