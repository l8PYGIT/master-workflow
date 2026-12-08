#!/usr/bin/env python3
"""Safe Antigravity PreToolUse hook for noisy read-only/test/lint commands via rtk.

Guarantees:
1. Never bypasses Antigravity permission checks (always emits decision="ask").
2. Never wraps compound shell chains, pipes, redirects, subshells, multiline
   commands, daemons (IsDaemon=true), mutating git commands, or machine-parsed
   flags (--porcelain, --json, --format, --name-only).
3. Delegates exact subcommand translation to `rtk rewrite` so invalid `rtk`
   invocations (e.g. `rtk eslint` instead of `rtk lint`) never occur.
4. Fails open (`{"decision": "ask"}`) on any error or when `rtk` is absent.
"""

from __future__ import annotations

import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

FORBIDDEN_SUBSTRINGS = ("\n", "\r", "|", "&", ";", ">", "<", "$(", "`")
MACHINE_FLAG_PREFIXES = ("--porcelain", "--json", "--format", "--name-only", "--name-status")

SAFE_GIT_SUBCOMMANDS = frozenset({"status", "diff", "log", "show", "branch"})
GIT_OPTS_WITH_ARG = frozenset({"-C", "-c", "--git-dir", "--work-tree", "--namespace"})

SAFE_STANDALONE_BINS = frozenset({
    "pytest",
    "vitest",
    "jest",
    "tsc",
    "mypy",
    "eslint",
    "golangci-lint",
})
SAFE_SUBCOMMANDS = {
    "cargo": frozenset({"test", "check", "clippy", "build"}),
    "go": frozenset({"test", "vet"}),
    "playwright": frozenset({"test"}),
    "ruff": frozenset({"check"}),
    "bun": frozenset({"test"}),
}
SAFE_NPM_RUN_SCRIPTS = frozenset({"test", "lint", "typecheck", "check", "build"})


def find_rtk_binary() -> tuple[str | None, bool]:
    """Return (rtk_path, on_default_path)."""
    override = os.environ.get("RTK_BIN_OVERRIDE")
    if override:
        p = Path(override)
        return (str(p), False) if (p.is_file() and os.access(p, os.X_OK)) else (None, False)

    found = shutil.which("rtk")
    if found:
        return found, True

    home = Path.home()
    for candidate in (
        home / ".local" / "bin" / "rtk",
        home / ".cargo" / "bin" / "rtk",
        Path("/usr/local/bin/rtk"),
        Path("/usr/bin/rtk"),
    ):
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate), False
    return None, False


def git_subcommand(tokens: list[str]) -> str | None:
    i = 1
    while i < len(tokens):
        tok = tokens[i]
        if tok in GIT_OPTS_WITH_ARG:
            i += 2
            continue
        if tok.startswith("-"):
            i += 1
            continue
        return tok
    return None


def is_safe_noisy_command(tokens: list[str]) -> bool:
    if not tokens:
        return False
    binary = Path(tokens[0]).name
    if binary == "rtk":
        return False

    for tok in tokens[1:]:
        if tok.startswith(MACHINE_FLAG_PREFIXES):
            return False

    if binary == "git":
        sub = git_subcommand(tokens)
        if sub == "diff" and "--quiet" in tokens:
            return False
        return sub in SAFE_GIT_SUBCOMMANDS

    if binary in SAFE_STANDALONE_BINS:
        return True

    if binary in SAFE_SUBCOMMANDS:
        return len(tokens) >= 2 and tokens[1] in SAFE_SUBCOMMANDS[binary]

    if binary in ("npm", "pnpm"):
        if binary == "pnpm" and len(tokens) >= 2 and tokens[1] in ("list", "outdated"):
            return True
        return len(tokens) >= 3 and tokens[1] == "run" and tokens[2] in SAFE_NPM_RUN_SCRIPTS

    return False


def compute_response(raw_stdin: str) -> dict:
    default = {"decision": "ask"}
    if not raw_stdin.strip():
        return default

    data = json.loads(raw_stdin)
    tool_call = data.get("toolCall") or {}
    if tool_call.get("name") != "run_command":
        return default

    args = tool_call.get("args") or {}
    if args.get("IsDaemon"):
        return default

    cmd = args.get("CommandLine")
    if not isinstance(cmd, str):
        return default
    cmd_stripped = cmd.strip()
    if not cmd_stripped or any(s in cmd_stripped for s in FORBIDDEN_SUBSTRINGS):
        return default

    try:
        tokens = shlex.split(cmd_stripped)
    except ValueError:
        return default

    if not is_safe_noisy_command(tokens):
        return default

    rtk_bin, on_path = find_rtk_binary()
    if not rtk_bin:
        return default

    proc = subprocess.run(
        [rtk_bin, "rewrite", cmd_stripped],
        text=True,
        capture_output=True,
        timeout=2,
    )
    if proc.returncode not in (0, 3):
        return default

    rewritten = proc.stdout.strip()
    if not rewritten or rewritten == cmd_stripped:
        return default

    if not on_path and rewritten.startswith("rtk "):
        rewritten = f"{shlex.quote(rtk_bin)} {rewritten[4:]}"

    return {
        "decision": "ask",
        "overwrite": {"CommandLine": rewritten},
    }


def main() -> None:
    try:
        resp = compute_response(sys.stdin.read())
    except Exception:
        resp = {"decision": "ask"}
    sys.stdout.write(json.dumps(resp) + "\n")


if __name__ == "__main__":
    main()
