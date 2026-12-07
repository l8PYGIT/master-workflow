<p align="center">
  <img src="./assets/banner.jpg" alt="Master Workflow — Senior Engineer Orchestrator for AI Coding Agents" width="100%" />
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Antigravity-Plugin-6366F1?style=for-the-badge" alt="Antigravity Plugin" /></a>
  <a href="#compatible-ecosystems"><img src="https://img.shields.io/badge/Skills_%2B_MCP-Orchestrator-22D3EE?style=for-the-badge" alt="Skills + MCP Orchestrator" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-A855F7?style=for-the-badge" alt="MIT License" /></a>
  <a href="./README.fa.md"><img src="https://img.shields.io/badge/فارسی-README.fa.md-10B981?style=for-the-badge" alt="Persian README" /></a>
</p>

<h3 align="center">
  Stop manually invoking 15 skills every time you start a project.<br/>
  Let one disciplined <strong>Senior Engineer Orchestrator</strong> coordinate your entire Skills &amp; MCP toolbelt automatically.
</h3>

---

## Why Master Workflow?

Modern AI coding setups quickly accumulate powerful skills and MCP servers — **Superpowers**, **Ponytail**, **Context7**, **Serena LSP**, **Sequential Thinking**, **Memory Graph**, **Fetch**, **RTK**, **OpenSpec**, **Beads**, **UI/UX Pro Max**, **Emil Design Engineering**, **Modern Web Guidance**, **Chrome DevTools**, and **Caveman**.

The problem isn't lacking tools — it's **orchestration friction**:
- Remembering to invoke the right skill at the right moment slows you down.
- Calling every skill blindly wastes tokens and bloats context.
- Without a clear lifecycle, agents jump straight into coding without thinking, verifying docs, or testing.

**Master Workflow** solves this with two lightweight pieces:
1. **`rules/AGENTS.md`** (~18 lines, ultra-low token overhead) — sets a **Senior / Principal Software Engineer** mindset and auto-routes non-trivial work to the orchestrator.
2. **`skills/master-workflow/SKILL.md`** — a progressive-disclosure, 5-phase engineering playbook that activates **only the exact skills and MCP servers relevant to the current phase** (e.g., automatically skipping UI/UX tools on pure backend/CLI tasks).

---

## Architecture & 5-Phase Lifecycle

```mermaid
flowchart LR
    P0["Phase 0: Orient & Scope<br/>/teamwork check • Memory • Beads • Serena • RTK"] -->
    P1["Phase 1: Think & Design<br/>Sequential Thinking • Brainstorming • Context7 • Fetch • Plan/OpenSpec"] -->
    P2["Phase 2: UI/UX & Motion<br/>(Web/UI only)<br/>Modern Web • UI/UX Pro Max • Emil"] -->
    P3["Phase 3: Lean Build<br/>Ponytail (YAGNI) • Superpowers TDD • Parallel Subagents"] -->
    P4["Phase 4: Verify & Ship<br/>Systematic Debugging • Chrome DevTools • break-ui • Verification • Memory"]
```

### Key Behaviors
- **Senior / Principal Engineer Mindset**: Owns architecture, security, data integrity, failure modes, and edge cases — pushes back constructively on vague or risky specs instead of blindly agreeing.
- **Proactive Slash Command Guidance**: Automatically suggests `/teamwork` upfront on large multi-module/full-stack projects (plus `/grill-me`, `/plan`, `/boost`, `/goal`, and `/compact` when they fit).
- **Zero-Guess API Grounding**: Verifies library and framework APIs against live documentation via `context7` or `web-fetch` before writing code.
- **Token-Efficient by Default**: Uses `serena` LSP symbol lookup on medium/large repos, `rtk` for noisy terminal/test logs, and `ponytail` to eliminate over-engineering and dead abstractions.
- **RTL & Modern UI Excellence**: Automatically applies `--rtl` guidance for Persian/Arabic/Hebrew interfaces in `ui-ux-pro-max`, combined with `modern-web-guidance` and Emil Kowalski's design engineering skills (`pick-ui-library`, `animate`, `choreograph`, `break-ui`, `mobile-native`, `fix-layout-shift`).

---

## Coordinated Skills & MCP Matrix

| Phase / Need | Skill or MCP Server Activated |
| :--- | :--- |
| **Large multi-module / full-stack project** | Proactively recommends `/teamwork` (and `/plan`, `/grill-me`, `/boost`, `/goal`) |
| **Complex reasoning & trade-offs** | `sequential-thinking` MCP |
| **Cross-session architecture memory** | `memory-graph` MCP |
| **Up-to-date library & framework docs** | `context7` MCP |
| **Clean Markdown from doc/RFC URLs** | `web-fetch` MCP |
| **Symbol-level code navigation & edits** | `serena` MCP (LSP) |
| **Compact shell, git & test logs** | `rtk` (`rtk git diff`, `rtk pytest`, `rtk npm test`) |
| **Anti-over-engineering & minimal diffs** | `ponytail`, `ponytail-review`, `ponytail-audit` |
| **Spec, design, TDD, debug & verification** | `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion` (`Superpowers`) |
| **Brownfield delta specifications** | `openspec-propose`, `openspec-apply-change`, `openspec-archive-change` |
| **Long-horizon task dependency graph** | `beads` (`bd`) |
| **Modern web standards & design systems** | `modern-web-guidance`, `ui-ux-pro-max` (`--design-system`, `--rtl`), `design-system`, `ui-styling` |
| **Micro-interactions, motion & UI stress-tests** | `ask-emil`, `emil-design-eng`, `pick-ui-library`, `prototype`, `animate`, `choreograph`, `gestures`, `break-ui`, `mobile-native`, `fix-layout-shift`, `review-animations`, `learn-taste` |
| **Live browser, accessibility & LCP audit** | `chrome-devtools`, `a11y-debugging`, `debug-optimize-lcp` |
| **Terse output & compact commits** | `caveman`, `caveman-commit`, `caveman-review` |

> **Graceful degradation:** You don't need every single plugin above installed. Master Workflow coordinates whichever tools are available in your environment and skips anything irrelevant to your task.

---

## Installation

### Google Antigravity (Recommended — Global Plugin)

Clone directly into your Antigravity plugins directory:

```bash
git clone https://github.com/l8PYGIT/master-workflow.git ~/.gemini/config/plugins/master-workflow
```

Antigravity automatically discovers `plugin.json`, loads `rules/AGENTS.md`, and exposes `/master-workflow` starting on your next turn. You can toggle the entire plugin on or off anytime from **Customizations → Master Dev Workflow**.

### Project-Scoped Installation (Team Repo)

Copy the skill and rule into your repository's `.agents/` directory:

```bash
mkdir -p .agents/skills .agents/rules
cp -r master-workflow/skills/master-workflow .agents/skills/
cp master-workflow/rules/AGENTS.md .agents/rules/master-workflow.md
```

### Compatible Ecosystems

Because `skills/master-workflow/SKILL.md` and `rules/AGENTS.md` follow the open Agent Skills & `AGENTS.md` conventions, it also works with **Claude Code**, **Cursor**, **Codex CLI**, **OpenCode**, and **Windsurf** by copying `skills/master-workflow/` into your agent's skills directory.

---

## Usage Examples

### 1. Starting a New Project (No Skill Names Needed)
> "Build a Persian (RTL) task dashboard with Next.js, Tailwind, backend API, authentication, and progress charts."

Master Workflow automatically:
1. Evaluates scale and offers `/teamwork` if you want parallel multi-agent execution.
2. Recalls past preferences from `memory-graph` and verifies current Next.js/Tailwind docs via `context7`.
3. Reasons through auth/security architecture via `sequential-thinking` + `brainstorming`.
4. Generates an RTL-safe visual system via `modern-web-guidance` + `ui-ux-pro-max --rtl` + `emil` (`pick-ui-library`, `animate`).
5. Implements cleanly with `ponytail` (no bloat) + `test-driven-development` + `rtk`.
6. Verifies live layout, mobile quirks, worst-case text, and real test/build passes before declaring done.

### 2. Reviewing & Auditing an Existing Codebase
> "Review and audit this codebase as a senior engineer (report only first): prioritize bugs, security issues, performance bottlenecks, over-engineered/dead code, and missing tests."

Master Workflow uses `serena` for low-token symbol inspection, `ponytail-audit` for bloat/risk detection, and `sequential-thinking` for root-cause analysis — then waits for your approval before applying minimal, test-backed fixes.

### 3. Explicit Invocation
Invoke anytime directly with:
```text
/master-workflow
```

---

## Repository Structure

```text
master-workflow/
├── plugin.json                        # Antigravity plugin manifest
├── rules/
│   └── AGENTS.md                      # Lightweight Senior Engineer auto-routing rule
├── skills/
│   └── master-workflow/
│       └── SKILL.md                   # Complete 5-phase orchestration playbook
├── assets/
│   ├── banner.jpg                     # GitHub README hero banner
│   └── logo.svg                       # Vector plugin logo
├── README.md                          # English documentation
├── README.fa.md                       # Persian documentation (مستندات فارسی)
└── LICENSE                            # MIT License
```

---

## Customization

Edit `skills/master-workflow/SKILL.md` to add or remove tools matching your personal stack, and edit `rules/AGENTS.md` to tune your always-on engineering guardrails. Keep `rules/AGENTS.md` short (< 25 lines) so baseline token overhead stays minimal.

---

## License

Released under the [MIT License](./LICENSE).
