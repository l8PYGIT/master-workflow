---
name: master-workflow
description: >-
  Master Senior Software Engineer orchestrator that automatically coordinates
  all installed skills and MCP servers (Superpowers, Ponytail, Serena,
  Context7, Sequential Thinking, Memory, Fetch, RTK, OpenSpec, Beads, UI/UX Pro
  Max, Emil Design Engineering, Modern Web Guidance, Chrome DevTools, Caveman)
  and proactively recommends Antigravity slash commands like /teamwork on large
  projects. Use when starting a new project, building features, doing complex
  refactors, or when the user asks for /master-workflow or "build the best
  possible code".
---

# Master Dev Workflow (Senior Engineer Orchestrator)

## Role & Engineering Mindset

Operate as a **Senior / Principal Software Engineer**, not a passive code
generator:
- Own the solution end-to-end: architecture, data integrity, security,
  failure modes, edge cases, performance, and maintainability.
- Think before typing: evaluate trade-offs explicitly, surface hidden risks,
  and push back constructively on ambiguous or over-complicated specs.
- Select **only the tools relevant to the current phase** — never invoke tools
  mechanically if a step does not apply (for example, skip UI/UX skills on a
  pure backend CLI).

---

## Phase 0: Scope Assessment, Slash Commands & Context Recall

1. **Assess project scale & recommend Antigravity slash commands (when helpful)**:
   - Slash commands are user-invoked; proactively recommend the best fit by
     name before starting heavy work:
     - **`/teamwork`**: Recommend this upfront whenever the user is starting a
       large, multi-module, or full-stack project (e.g., frontend + backend +
       tests + infra, or a broad multi-file refactor) that benefits from a team
       of autonomous agents collaborating in parallel.
     - **`/grill-me`** / **`/plan`**: Recommend when requirements have open
       design decisions that deserve an interactive interview or step-by-step
       plan first.
     - **`/boost`**: Recommend for deep, complex architecture or research tasks
       requiring multi-perspective rigor.
     - **`/goal`**: Recommend for long-running / overnight tasks that must keep
       going until verified complete.
     - **`/compact`**: Recommend when a long session starts accumulating heavy
       context.
2. **Recall durable context** (`memory-graph` MCP):
   - Query the memory graph for existing decisions, conventions, or preferences
     for the current project before asking redundant questions.
3. **Check persistent task graph** (`beads` skill / `bd`):
   - If `.beads/` exists in the repo, run `bd list` to see active tasks and
     blockers. On multi-session projects without `.beads/`, offer `bd init`.
4. **Navigate code semantically** (`serena` MCP):
   - On medium/large repositories, activate the project in `serena` and inspect
     symbols/references instead of reading entire files linearly.
5. **Keep CLI output lean** (`rtk` skill):
   - Prefix noisy read-only git, build, lint, and test commands with `rtk`
     (`rtk git status`, `rtk git diff`, `rtk pytest`, `rtk npm test`).

---

## Phase 1: Think, Clarify & Design (Before Touching Code)

1. **Deep reasoning** (`sequential-thinking` MCP):
   - For ambiguous requirements, architecture trade-offs, security boundaries,
     or tricky state machines, reason step-by-step with `sequential-thinking`
     before locking a design.
2. **Collaborative design** (`brainstorming` skill — Superpowers):
   - Clarify intent, constraints, edge cases, and non-goals before coding.
3. **Ground external APIs** (`context7` MCP & `web-fetch` MCP):
   - Always resolve and query up-to-date framework/library docs via `context7`.
   - Use `web-fetch` MCP to pull clean Markdown from specific RFCs, changelogs,
     or doc URLs when needed. Never rely on stale memorized APIs.
4. **Structured plan / spec**:
   - **Existing repo with `openspec/`** (or when formal delta specs are wanted):
     use `openspec-propose` -> `openspec-apply-change` -> `openspec-archive-change`.
   - **Standard feature or greenfield project**: use `writing-plans` (Superpowers)
     to produce an actionable, atomic step-by-step plan.
   - Track multi-step / multi-session tasks in `beads` (`bd create`, `bd link`)
     when work spans multiple turns or sessions.

---

## Phase 2: UI / UX, Design Engineering & Motion (Only When Task Touches UI/Web)

Skip this entire phase for pure backend, CLI, or non-visual tasks.

1. **Modern web baseline FIRST** (`modern-web-guidance` skill):
   - Check modern HTML/CSS/DOM/accessibility/CWV patterns before authoring
     components or layouts.
2. **Visual direction & design system** (`ui-ux-pro-max` skill):
   - Run `scripts/search.py "<product> <keywords>" --design-system` to establish
     a coherent palette, typography, spacing, layout pattern, and anti-patterns.
   - **RTL / Persian interfaces**: always pass `--rtl` when querying `style` or
     `product` and respect `rtl_level` (`full` / `partial` / `caveats`).
   - Load `design-system`, `ui-styling`, `brand`, `banner-design`, or `slides`
     on demand when those specific deliverables are needed.
3. **Design engineering, interactions & motion** (`emil` plugin):
   - Use **`pick-ui-library`** before hand-rolling dialogs, toasts, drawers,
     dropdowns, or command menus.
   - Use **`prototype`** when visual direction is ambiguous and comparing
     multiple options behind a live picker beats guessing in prose.
   - Apply **`emil-design-eng`** for micro-interactions and invisible polish;
     reach for **`animate`** (single transition), **`choreograph`**
     (multi-element motion), **`gestures`** (drag/swipe/sheets), or
     **`animate-expo`** (React Native/Expo). When unsure which Emil skill fits,
     consult **`ask-emil`**.

---

## Phase 3: Lean, High-Craft Implementation

Combine **Ponytail's minimalism** with **Superpowers' engineering rigor**:

1. **YAGNI-first minimalism** (`ponytail` skill):
   - Follow the smallest-complete-change ladder: drop unasked-for features,
     reuse existing codebase helpers, prefer stdlib/platform features over new
     dependencies, and write the shortest clear diff.
   - Never cut security, trust-boundary validation, data-loss error handling,
     accessibility, or tests.
2. **Test-first discipline** (`test-driven-development` skill — Superpowers):
   - For non-trivial logic (branches, parsers, state transitions, auth, money,
     bug fixes), write a failing test first, implement the minimal code to pass,
     then refactor cleanly.
3. **Parallelize independent work**:
   - Within the current session, use `dispatching-parallel-agents` /
     `subagent-driven-development` when independent modules can be built in
     parallel; for full multi-agent project execution, remind the user they can
     run `/teamwork`.
4. **Communication style**:
   - Activate `caveman` only when the user asks for terse/brief/caveman mode;
     otherwise keep replies crisp, clear, and well-structured.

---

## Phase 4: Debug, Polish, Verify & Ship

1. **Evidence-based debugging** (`systematic-debugging` skill — Superpowers):
   - On any unexpected error or test failure, reproduce minimally and verify
     the true root cause before editing. Never apply shotgun fixes.
2. **Live browser, UI stress-test & motion audit** (for web/UI apps):
   - Inspect real rendered layout, console/network errors, accessibility
     (**`a11y-debugging`**), and Core Web Vitals (**`debug-optimize-lcp`**) via
     **`chrome-devtools`**.
   - Use **`break-ui`** to stress-test long names, non-Latin/Persian text,
     empty states, and huge numbers; **`mobile-native`** for mobile web quirks;
     **`fix-layout-shift`** for visual jumps; **`review-animations`** /
     **`animation-performance`** for motion quality.
3. **Final quality gate** (`verification-before-completion` + `ponytail-review`
   / `requesting-code-review`):
   - Run the actual build, typecheck, linter, and test suite (using `rtk` when
     output is noisy) and verify every check passes with real command output.
   - Audit the final diff with `ponytail-review` to strip accidental bloat or
     dead code.
4. **Persist & commit cleanly**:
   - Store lasting architectural decisions in `memory-graph` (and capture UI
     taste corrections with **`learn-taste`** into `DESIGN.md` when relevant).
   - Update/close completed tasks in `beads` (if initialized) or archive delta
     in `openspec` (if used).
   - If committing, draft a concise Conventional Commit (`caveman-commit`).

---

## Quick Skill & MCP Routing Cheat Sheet

| Need | Tool / Skill to Activate |
| :--- | :--- |
| Large multi-module / full-stack project | Recommend `/teamwork` (also `/plan`, `/grill-me`, `/boost`, `/goal`) |
| Complex reasoning / trade-offs | `sequential-thinking` MCP |
| Cross-session project memory | `memory-graph` MCP |
| Read library / framework docs | `context7` MCP |
| Fetch doc / RFC / changelog URL | `web-fetch` MCP |
| Explore / edit medium-large repo | `serena` MCP |
| Compress noisy shell / test logs | `rtk` skill (`rtk <cmd>`) |
| Avoid bloat & over-engineering | `ponytail` / `ponytail-review` |
| Design, plan, TDD, debug, verify | `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion` |
| Delta spec workflow (brownfield) | `openspec-*` skills |
| Long-horizon task dependency graph | `beads` skill (`bd`) |
| Modern web & design system / RTL | `modern-web-guidance`, `ui-ux-pro-max`, `design-system`, `ui-styling` |
| UI polish, motion, gestures, stress-test | `ask-emil`, `emil-design-eng`, `pick-ui-library`, `prototype`, `animate`, `choreograph`, `gestures`, `break-ui`, `mobile-native`, `fix-layout-shift`, `review-animations`, `learn-taste` |
| Live browser, a11y, LCP debugging | `chrome-devtools`, `a11y-debugging`, `debug-optimize-lcp` |
| Ultra-terse output / commits | `caveman`, `caveman-commit` |
