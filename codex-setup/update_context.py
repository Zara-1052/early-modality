# codex-setup/update_context.py
"""Change only the approved top-level context settings, preserving other TOML text."""

import os
from pathlib import Path
import tomllib

home = Path.home() / ".codex"
path = home / "config.toml"
original = path.read_bytes()
before = tomllib.loads(original.decode())
target = dict(model_context_window=872000, model_auto_compact_token_limit=760000,
              model_post_turn_compact_threshold_percent=0)
if before.get("project_doc_max_bytes") != 131072 or before.get("model") != "gpt-6.3-astra":
    raise ValueError("Unexpected document limit or model")
if all(before.get(key) == value for key, value in target.items()):
    print("Context settings already match")
    raise SystemExit(0)
old = b"model_context_window = 828000\n"
if original.count(old) != 1:
    raise ValueError("Expected one existing 828000 context entry")
new = "".join(f"{key} = {value}\n" for key, value in target.items()).encode()
updated = original.replace(old, new)
if tomllib.loads(updated.decode()) != (before | target):
    raise ValueError("Unexpected change outside the three context settings")


def save(destination, contents):
    with os.fdopen(os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as stream:
        stream.write(contents)
        stream.flush()
        os.fsync(stream.fileno())
    if destination.read_bytes() != contents:
        raise OSError(f"Read-back mismatch at {destination}")


backup = home / "backup-before-astra" / "config-before-context.toml"
if not backup.exists():
    save(backup, original)
if backup.read_bytes() != original:
    raise ValueError("Snapshot exists but differs from live config")
print("Backup verified", backup)
staged = home / "config-context-staged.toml"
save(staged, updated)
if path.read_bytes() != original:
    raise ValueError("Concurrent config edit. No change to live config.")
os.replace(staged, path)
if path.read_bytes() != updated:
    raise OSError("Unexpected installed content")
print("Verified only these settings changed", target)
