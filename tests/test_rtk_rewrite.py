import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "hooks" / "rtk_rewrite.py"


def run_hook(payload: dict | str, env: dict | None = None) -> tuple[int, dict]:
    raw = payload if isinstance(payload, str) else json.dumps(payload)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT_PATH)],
        input=raw,
        text=True,
        capture_output=True,
        env=env,
        timeout=5,
    )
    return proc.returncode, json.loads(proc.stdout)


def make_payload(cmd: str, is_daemon: bool = False, tool_name: str = "run_command") -> dict:
    args = {"CommandLine": cmd}
    if is_daemon:
        args["IsDaemon"] = True
    return {
        "hookEventName": "PreToolUse",
        "toolCall": {"id": "t1", "name": tool_name, "args": args},
    }


class TestRtkRewriteHook(unittest.TestCase):
    def test_rewrites_safe_noisy_git_commands(self):
        cases = {
            "git status": "rtk git status",
            "git status -sb": "rtk git status -sb",
            "git diff": "rtk git diff",
            "git diff HEAD~1": "rtk git diff HEAD~1",
            "git log -n 10 --oneline": "rtk git log -n 10 --oneline",
            "git show HEAD": "rtk git show HEAD",
            "git -C /tmp/my-repo status": "rtk git -C /tmp/my-repo status",
            "git -C /tmp/my-repo diff --stat": "rtk git -C /tmp/my-repo diff --stat",
        }
        for cmd, expected in cases.items():
            with self.subTest(cmd=cmd):
                rc, out = run_hook(make_payload(cmd))
                self.assertEqual(rc, 0)
                self.assertEqual(out["decision"], "ask")
                self.assertTrue(out["overwrite"]["CommandLine"].endswith(expected[4:]))
                self.assertIn("rtk ", out["overwrite"]["CommandLine"])

    def test_rewrites_safe_noisy_test_and_lint_commands(self):
        cases = {
            "pytest": "rtk pytest",
            "pytest tests/unit -q": "rtk pytest tests/unit -q",
            "cargo test": "rtk cargo test",
            "cargo check": "rtk cargo check",
            "cargo clippy": "rtk cargo clippy",
            "cargo build": "rtk cargo build",
            "go test ./...": "rtk go test ./...",
            "vitest run": "rtk vitest",
            "jest src/app.test.ts": "rtk jest src/app.test.ts",
            "playwright test": "rtk playwright test",
            "npm run test": "rtk npm run test",
            "pnpm list": "rtk pnpm list",
            "pnpm run typecheck": "rtk pnpm run typecheck",
            "bun test": "rtk bun test",
            "tsc --noEmit": "rtk tsc --noEmit",
            "ruff check .": "rtk ruff check .",
            "mypy src": "rtk mypy src",
            "eslint src/": "rtk lint src/",
            "golangci-lint run": "rtk golangci-lint run",
        }
        for cmd, expected_suffix in cases.items():
            with self.subTest(cmd=cmd):
                rc, out = run_hook(make_payload(cmd))
                self.assertEqual(rc, 0)
                self.assertEqual(out["decision"], "ask")
                self.assertIn("overwrite", out)
                self.assertTrue(
                    out["overwrite"]["CommandLine"].endswith(expected_suffix[4:]),
                    f"got {out['overwrite']['CommandLine']} expected *{expected_suffix[4:]}",
                )

    def test_never_rewrites_unsupported_or_mutating_or_machine_parsed_commands(self):
        cases = [
            "npm test",
            "pnpm test",
            "npm install react",
            "cargo publish",
            "git push origin main",
            "git pull",
            "git commit -m 'fix'",
            "git reset --hard",
            "git checkout -b feat",
            "git clean -fd",
            "git apply fix.patch",
            "git status --porcelain",
            "git log -n 1 --format=%an",
            "git diff --name-only",
            "git diff --quiet",
            "git rev-parse HEAD",
        ]
        for cmd in cases:
            with self.subTest(cmd=cmd):
                rc, out = run_hook(make_payload(cmd))
                self.assertEqual(rc, 0)
                self.assertEqual(out, {"decision": "ask"})

    def test_never_rewrites_compound_piped_redirected_multiline_or_already_rtk(self):
        cases = [
            "rtk git status",
            "/usr/local/bin/rtk pytest",
            "git status && rm -rf /tmp/foo",
            "git diff > changes.patch",
            "git log | head -n 5",
            "pytest; echo done",
            "pytest || true",
            "pytest $(find tests -name '*.py')",
            "pytest `ls`",
            "git status\necho hi",
            "python3 app.py",
            "rm -rf /tmp/test",
            "pytest --json",
        ]
        for cmd in cases:
            with self.subTest(cmd=cmd):
                rc, out = run_hook(make_payload(cmd))
                self.assertEqual(rc, 0)
                self.assertEqual(out, {"decision": "ask"})

    def test_never_rewrites_daemon_commands(self):
        rc, out = run_hook(make_payload("npm run test", is_daemon=True))
        self.assertEqual(rc, 0)
        self.assertEqual(out, {"decision": "ask"})

    def test_resolves_full_rtk_path_when_stripped_from_path(self):
        stripped_env = {"PATH": "/usr/bin:/bin", "HOME": os.environ["HOME"]}
        rc, out = run_hook(make_payload("git status"), env=stripped_env)
        self.assertEqual(rc, 0)
        self.assertEqual(out["decision"], "ask")
        self.assertTrue(out["overwrite"]["CommandLine"].endswith("/rtk git status"))

    def test_graceful_fallback_when_rtk_missing_or_malformed_json(self):
        rc, out = run_hook("{not valid json")
        self.assertEqual(rc, 0)
        self.assertEqual(out, {"decision": "ask"})

        rc2, out2 = run_hook(
            make_payload("git status"),
            env={"PATH": "/nonexistent", "HOME": "/nonexistent", "RTK_BIN_OVERRIDE": "/nonexistent/rtk"},
        )
        self.assertEqual(rc2, 0)
        self.assertEqual(out2, {"decision": "ask"})


if __name__ == "__main__":
    unittest.main()
