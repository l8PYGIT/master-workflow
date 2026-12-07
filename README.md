<p align="center">
  <img src="./assets/banner.jpg" alt="Master Workflow — Principal Engineer Playbook & Precedence Rules for AI Coding Agents" width="100%" />
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Antigravity-Plugin_v2.0-6366F1?style=for-the-badge" alt="Antigravity Plugin v2.0" /></a>
  <a href="#conflict--tool-precedence-tie-breakers"><img src="https://img.shields.io/badge/Zero--Bloat-Tie--Breakers-22D3EE?style=for-the-badge" alt="Zero-Bloat Tie-Breakers" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-A855F7?style=for-the-badge" alt="MIT License" /></a>
  <a href="./README.fa.md"><img src="https://img.shields.io/badge/فارسی-README.fa.md-10B981?style=for-the-badge" alt="Persian README" /></a>
</p>

<h3 align="center">
  70+ skills installed shouldn't mean 50,000 wasted tokens before line one of code.<br/>
  <strong>Master Workflow v2.0</strong> enforces deterministic conflict tie-breakers on daily tasks and a lazy-loaded 4-stage Principal Engineer playbook on greenfield builds.
</h3>

---

## What Changed in v2.0?

Most "orchestrator" prompts hurt agent quality by forcing the model to cascade-load 10+ conflicting skills on every single turn. **Master Workflow v2.0** eliminates context thrashing with a strict split:

1. **`rules/AGENTS.md` (Always-On Tie-Breakers, 27 lines)** — does **not** force-load `master-workflow` on routine edits. Instead, it resolves ideological conflicts between installed plugins using observable conditions (`ponytail` vs. `test-driven-development`, `emil` motion vs. `ui-ux-pro-max` GSAP presets, single task tracker precedence, and model-invocable skills vs. user-only `/slash` commands).
2. **`skills/master-workflow/SKILL.md` (On-Demand Playbook, < 500 words)** — loads **only** on greenfield projects, multi-module architectural refactors, or explicit `/master-workflow` invocations, guiding the agent through 4 crisp stages without repeating built-in system prompt catalogs.

---

## Architecture & 4-Stage Greenfield Playbook

```mermaid
flowchart LR
    S1["Stage 1: Architecture Contract<br/>Memory Graph • Brainstorming • Context7 • Single Plan"] -->
    S2["Stage 2: UI & RTL Tokens<br/>(UI tasks only)<br/>Modern Web • UI/UX Pro Max (--rtl) • Primitives"] -->
    S3["Stage 3: Vertical Slices<br/>Ponytail Minimalism • Targeted TDD • Emil Motion"] -->
    S4["Stage 4: Hard Verification<br/>Build/Tests (RTK) • Browser Subagent • break-ui • Final Diff Audit"]
```

### Conflict & Tool Precedence (Tie-Breakers)

| Conflict / Decision | Deterministic Rule in `v2.0` |
| :--- | :--- |
| **`ponytail` vs. `test-driven-development`** | **Default to `ponytail`** (smallest complete diff, stdlib first). Escalate to strict Red-Green TDD **only** for auth/security, money/billing, parsers, state machines, and bug regressions. |
| **Multiple Task Trackers** | Pick **one** source of truth per repo: `openspec/` -> `.beads/` (`bd`, never `bd init` unprompted) -> native `update_steps`. |
| **File Reading vs. LSP** | Use `serena_serena-lsp` symbol navigation when a repository exceeds `50` source files. |
| **UI Tokens vs. Motion Philosophy** | Use `ui-ux-pro-max` (`python3 "$HOME/.../search.py"`, plus `--rtl` for Persian/Arabic/Hebrew) **once** for palettes/tokens; **Emil** (`emil-design-eng`, `animate`, `choreograph`, `gestures`) overrides GSAP presets for interactions and motion. |
| **User-Only Emil Slash Skills** | Never auto-invoke `disable-model-invocation: true` skills (`/ask-emil`, `/pick-ui-library`, `/prototype`, `/review-animations`, `/learn-taste`); recommend them to the user as `/slash` commands when appropriate. |
| **Live Browser Verification** | Delegate rendered UI, console, and RTL checks to Antigravity's built-in `browser` subagent (and stress-test worst-case/Persian strings with `break-ui`). |

---

## Installation

### Google Antigravity (Global Plugin)

Clone directly into your Antigravity plugins directory (or `git pull` to upgrade from v1.0):

```bash
git clone https://github.com/l8PYGIT/master-workflow.git ~/.gemini/config/plugins/master-workflow
```

Antigravity discovers `plugin.json`, applies `rules/AGENTS.md` automatically, and exposes `/master-workflow` on demand.

### Project-Scoped Installation (Team Repo)

```bash
mkdir -p .agents/skills .agents/rules
cp -r master-workflow/skills/master-workflow .agents/skills/
cp master-workflow/rules/AGENTS.md .agents/rules/master-workflow.md
```

### Compatible Ecosystems

Follows the open Agent Skills (`SKILL.md`) and `AGENTS.md` specifications — compatible with **Google Antigravity**, **Claude Code**, **Cursor**, **Codex CLI**, **OpenCode**, and **Windsurf**.

---

## Usage Examples

### 1. Greenfield Full-Stack / RTL Build
```text
/master-workflow Build a Persian (RTL) invoicing & analytics app with Next.js, authentication, and billing ledger.
```
- Locks a concise **Architecture Contract** and verifies SDK docs via `context7` before scaffolding.
- Checks `--rtl` layout compatibility and exports CSS tokens via `ui-ux-pro-max`.
- Applies strict Red-Green TDD on auth and billing math while keeping UI glue minimal (`ponytail` + `emil-design-eng`).
- Verifies build/tests and inspects live RTL rendering via the `browser` subagent + `break-ui`.

### 2. Daily Feature / Bugfix (Zero Orchestrator Overhead)
Just ask normally — `AGENTS.md` keeps skills lazy-loaded, enforces `ponytail` minimalism, requires a failing regression test first on bug fixes, and blocks unverified completion claims.

---

## Repository Structure

```text
master-workflow/
├── plugin.json                        # Antigravity plugin manifest (v2.0.0)
├── rules/
│   └── AGENTS.md                      # Always-on Principal Engineer posture & conflict tie-breakers
├── skills/
│   └── master-workflow/
│       └── SKILL.md                   # On-demand 4-stage greenfield & refactor playbook (< 500 words)
├── assets/
│   ├── banner.jpg                     # GitHub README hero banner
│   └── logo.svg                       # Vector plugin logo
├── README.md                          # English documentation
├── README.fa.md                       # Persian documentation (مستندات فارسی)
└── LICENSE                            # MIT License
```

---

## License

Released under the [MIT License](./LICENSE).
