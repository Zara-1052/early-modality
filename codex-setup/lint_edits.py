#!/opt/homebrew/bin/python3
# ~/.codex/hooks/lint_edits.py
"""Send diagnostics for files in a Codex apply_patch event back to the agent."""

import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tomllib


CHECKED = {".r", ".rmd", ".yaml", ".yml", ".py", ".sh", ".bash", ".zsh", ".sb", ".sbatch", ".slurm"}
SHELLS = {"bash": "/bin/bash", "zsh": "/bin/zsh", "sh": "/bin/sh"}
R_CHECK = """
file <- commandArgs(TRUE)[1]
ignore <- c("line_length_linter", "object_name_linter", "object_usage_linter",
            "indentation_linter", "commented_code_linter", "brace_linter",
            "infix_spaces_linter", "cyclocomp_linter", "quotes_linter",
            "trailing_whitespace_linter", "object_length_linter")
findings <- as.data.frame(lintr::lint(file, cache = FALSE))
if (nrow(findings)) findings <- findings[!findings$linter %in% ignore, ]
for (i in seq_len(nrow(findings))) {
  cat(sprintf("line %d: %s [%s]\\n", findings$line_number[i], findings$message[i], findings$linter[i]))
}
"""
YAML_CHECK = 'invisible(yaml::read_yaml(commandArgs(TRUE)[1], eval.expr = FALSE))'
PY_CHECK = "import ast, pathlib, sys; ast.parse(pathlib.Path(sys.argv[1]).read_bytes(), sys.argv[1])"


def edited_files(patch, cwd, root):
    paths = []
    for line in patch.splitlines():
        if line.startswith(("*** Add File: ", "*** Update File: ")):
            paths.append(line.split(": ", 1)[1])
        elif line.startswith("*** Move to: "):
            paths[-1] = line.partition(": ")[2]
    for name in dict.fromkeys(paths):
        file = (cwd / name).resolve()
        if file.is_relative_to(root) and file.suffix.lower() in CHECKED and file.is_file():
            yield file


def project(cwd):
    config = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "config.toml"
    with config.open("rb") as stream:
        projects = tomllib.load(stream).get("projects", {})
    for directory in (cwd, *cwd.parents):
        entry = projects.get(str(directory))
        if entry is not None:
            return directory, entry.get("trust_level") == "trusted"
        if (directory / ".git").exists():
            return directory, False
    return cwd, False


def interpreter(name, file, root):
    # Use the closest project environment, then the interpreter on the hook's PATH.
    for directory in file.parents:
        for env in (".venv", "venv", ".conda"):
            candidate = directory / env / "bin" / name
            if candidate.is_file() and os.access(candidate, os.X_OK):
                return str(candidate)
        if directory == root:
            break
    executable = shutil.which(name, path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin")
    if not executable:
        raise FileNotFoundError(f"{name} is missing from the project environment and hook PATH")
    return executable


def shell_command(file):
    with file.open("rb") as stream:
        line = stream.readline(1024).decode("utf-8", errors="replace").strip()
    dialect = "zsh" if file.suffix.lower() == ".zsh" else "bash"
    if line.startswith("#!"):
        words = shlex.split(line[2:])
        dialect = Path(words[0]).name if words else ""
        if dialect == "env":
            dialect = next((word for word in words[1:] if not word.startswith("-") and "=" not in word), "")
    if dialect not in SHELLS:
        raise ValueError(f"Cannot syntax-check interpreter {dialect!r} as a shell")
    return [SHELLS[dialect], *(["-f"] if dialect == "zsh" else []), "-n", str(file)]


def check_command(file, root, trusted):
    suffix = file.suffix.lower()
    if suffix == ".py":
        python = interpreter("python3", file, root) if trusted else sys.executable
        return [python, "-I", "-B", "-S", "-c", PY_CHECK, str(file)]
    if suffix in {".r", ".rmd", ".yaml", ".yml"}:
        if not trusted:
            raise ValueError("Skipped R-based checks because this project is not marked trusted in Codex")
        check = R_CHECK if suffix in {".r", ".rmd"} else YAML_CHECK
        return [interpreter("Rscript", file, root), "-e", check, str(file)]
    return shell_command(file)


def lint(event):
    if event["hook_event_name"] != "PostToolUse" or event["tool_name"] != "apply_patch":
        return []
    cwd = Path(event["cwd"]).resolve()
    root, trusted = project(cwd)
    findings = []
    for file in edited_files(event["tool_input"]["command"], cwd, root):
        relative = file.relative_to(root)
        try:
            command = check_command(file, root, trusted)
            run = subprocess.run(command, cwd=root, capture_output=True, text=True,
                                 errors="replace", timeout=35)
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            findings.append(f"{relative}: {error}")
            continue
        output = (run.stdout + run.stderr).strip()
        if output or run.returncode:
            findings.append(f"{relative} ({command[0]}, exit {run.returncode})\n{output}")
    return findings


if __name__ == "__main__":
    results = lint(json.load(sys.stdin))
    if results:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": "Post-edit checks. Review the diagnostics below.\n" + "\n".join(results),
        }}))
