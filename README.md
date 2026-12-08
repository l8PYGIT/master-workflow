<p align="center">
  <img src="./assets/banner.jpg" alt="Master Workflow — Principal Engineer Playbook & Pragmatic Intuition for AI Coding Agents" width="100%" />
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Antigravity-Plugin_v2.1-6366F1?style=for-the-badge" alt="Antigravity Plugin v2.1" /></a>
  <a href="#narrow-scope--complete-plumbing-ponytail--pragmatic-intuition"><img src="https://img.shields.io/badge/Ponytail_%C3%97_Intuition-Zero--Bloat_Depth-22D3EE?style=for-the-badge" alt="Ponytail x Intuition" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-A855F7?style=for-the-badge" alt="MIT License" /></a>
  <a href="./README.fa.md"><img src="https://img.shields.io/badge/فارسی-README.fa.md-10B981?style=for-the-badge" alt="Persian README" /></a>
</p>

<h3 align="center">
  Stop choosing between "happy-path laziness" and "over-engineered bloat."<br/>
  <strong>Master Workflow v2.1</strong> combines deterministic skill tie-breakers, <strong>Pragmatic Intuition</strong> (closing unspoken edge cases), and a lazy-loaded 4-stage Principal Engineer playbook.
</h3>

---

## Architecture Overview (`v2.3`)

1. **`rules/AGENTS.md` (Always-On Ruthless Honesty, Default Intuition & Tie-Breakers)** — inlined into `<user_rules>` on every turn. Enforces **Zero-Sycophancy / Anti-Ego Engineering Critique** (blunt 1-line verdicts, `X/10` design scores, evidence-backed teardowns even of the agent's own prior ideas), activates **Pragmatic Intuition (the 5 Unspoken Gaps)** by default without requiring a slash command, and resolves plugin conflicts deterministically.
2. **`hooks.json` + `hooks/rtk_rewrite.py` (Permission-Safe Automatic `rtk` Hook)** — intercepts simple, noisy read-only git/test/lint commands (`git status/diff/log/show`, `pytest`, `cargo test/check/clippy/build`, `go test`, `vitest`, `jest`, `eslint`, `tsc`, `ruff check`, `mypy`) via `PreToolUse` and routes them through `rtk` automatically while preserving host permission checks (`decision: "ask"`), skipping compound/piped/mutating/daemon commands, and failing open if `rtk` is not installed.
3. **`skills/pragmatic-intuition/SKILL.md` (`/pragmatic-intuition`, < 450 words)** — turns terse or half-formed feature requests into production-complete changes by closing the **5 Unspoken Gaps** (idiom camouflage, caller blast-radius, defensive runtime/race guards, 4 UI states, and XY-problem radar) without adding unrequested features.
4. **`skills/master-workflow/SKILL.md` (`/master-workflow`, ~500 words)** — loads **only** on greenfield projects, multi-module architectural refactors, or explicit `/master-workflow` calls.

---

## Narrow Scope × Complete Plumbing (`ponytail` × `pragmatic-intuition`)

Most coding setups break in one of two ways: strict minimalism produces fragile 5-line happy-path code, while "be thorough" prompts produce bloated enterprise abstractions. `v2.1` separates them onto two orthogonal axes:

- **Horizontal Axis (`ponytail` = Scope Width)**: Never invent new rooms. Zero unrequested features, config flags, speculative wrappers, or unnecessary packages.
- **Vertical Axis (`pragmatic-intuition` = Execution Depth)**: Finish 100% of the plumbing inside the room the user asked for — silently closing 5 unspoken gaps:
  1. **Idiom Camouflage**: Read 2–3 neighboring files first and match existing naming, error handling, and house helpers.
  2. **Blast-Radius Closure**: Grep and update all affected callers, types, schemas, imports, mocks, and tests.
  3. **Defensive Plumbing**: Guard `null`/empty inputs, timeouts, double-submits/race conditions (`AbortController` / idempotency), and resource cleanup.
  4. **4 UI States** *(UI tasks)*: Ship `loading/disabled`, `empty`, `error`, and post-action state sync alongside the happy path.
  5. **XY-Problem Radar**: Flag hidden security, data-loss, or UX traps in 1–2 lines before blindly implementing a dangerous literal request.

---

## 4-Stage Greenfield Playbook (`/master-workflow`)

```mermaid
flowchart LR
    S1["Stage 1: Architecture Contract<br/>Memory Graph • Brainstorming • Context7 • Single Plan"] -->
    S2["Stage 2: UI & RTL Tokens<br/>(UI tasks only)<br/>Modern Web • UI/UX Pro Max (--rtl) • Primitives"] -->
    S3["Stage 3: Vertical Slices<br/>Ponytail × Pragmatic Intuition • Targeted TDD • Emil Motion"] -->
    S4["Stage 4: Hard Verification<br/>Build/Tests (RTK) • Browser Subagent • break-ui • Final Diff Audit"]
```

### Conflict & Tool Precedence Matrix

| Conflict / Decision | Deterministic Rule |
| :--- | :--- |
| **`ponytail` vs. `pragmatic-intuition`** | `ponytail` caps horizontal feature scope; `pragmatic-intuition` mandates vertical edge-case, caller, and 4-state UI completeness. |
| **`ponytail` vs. `test-driven-development`** | Default to `ponytail`; escalate to strict Red-Green TDD **only** for auth/security, money/billing, parsers, state machines, and bug fixes. |
| **Multiple Task Trackers** | Pick **one** tracker per repo: `openspec/` -> `.beads/` (`bd`, never `bd init` unprompted) -> native `update_steps`. |
| **File Reading vs. LSP** | Query symbols via `serena_serena-lsp` when a repository exceeds `50` source files. |
| **UI Tokens vs. Motion Philosophy** | Use `ui-ux-pro-max` (`--rtl` for Persian/Arabic/Hebrew) once for palettes/tokens; **Emil** (`emil-design-eng`, `animate`, `choreograph`, `gestures`) overrides GSAP presets for motion. |
| **User-Only Emil Slash Skills** | Recommend `/ask-emil`, `/pick-ui-library`, `/prototype`, `/review-animations`, `/learn-taste` to the user; never auto-invoke (`disable-model-invocation: true`). |
| **Live Browser Verification** | Delegate rendered UI, console, and RTL checks to Antigravity's built-in `browser` subagent + `break-ui`. |

---

## Installation

```bash
git clone https://github.com/l8PYGIT/master-workflow.git ~/.gemini/config/plugins/master-workflow
```

Upgrade an existing clone:

```bash
git -C ~/.gemini/config/plugins/master-workflow pull
```

---

## Repository Structure

```text
master-workflow/
├── plugin.json                              # Antigravity plugin manifest (v2.1.0)
├── rules/
│   └── AGENTS.md                            # Always-on Principal posture, Intuition & conflict tie-breakers
├── skills/
│   ├── master-workflow/
│   │   └── SKILL.md                         # On-demand 4-stage greenfield & refactor playbook (< 500 words)
│   └── pragmatic-intuition/
│       └── SKILL.md                         # Unspoken gap-filling & blast-radius protocol (< 350 words)
├── assets/
│   ├── banner.jpg                           # GitHub README hero banner
│   └── logo.svg                             # Vector plugin logo
├── README.md                                # English documentation
├── README.fa.md                             # Persian documentation (مستندات فارسی)
└── LICENSE                                  # MIT License
```

---

## License

Released under the [MIT License](./LICENSE).
