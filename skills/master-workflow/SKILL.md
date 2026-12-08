---
name: master-workflow
description: Use when starting a greenfield project from scratch, executing a multi-module architectural refactor, or when the user explicitly invokes /master-workflow.
---

# Master Dev Workflow (Principal Engineer Playbook)

## Overview

End-to-end execution contract for greenfield projects and multi-module refactors. Load sub-skills **lazily per stage** — never pre-read all skills upfront.

## Stage 1: Ruthless Architecture Contract (Before Code)

1. **Memory**: Query `memory-mcp_memory-graph` (`search_nodes`) for prior decisions on this project.
2. **Ruthless Trade-off & XY Audit**: Push back bluntly (zero sycophancy) on over-engineered, contradictory, or risky requirements. If data models, auth, or scope are open, run `brainstorming` (add `sequential-thinking_sequential-thinking` for multi-constraint security/state problems). Get user sign-off on a short **Architecture Contract** (stack, trust boundaries, failure modes, explicit non-goals) before scaffolding.
3. **SDK Grounding**: Verify current APIs via `context7_context7` (`resolve-library-id` -> `query-docs`) or `fetch-mcp_web-fetch`.
4. **One Plan**: Use `openspec-propose` if `openspec/` exists; otherwise write an atomic plan via `writing-plans` and track active steps in `update_steps` (touch `bd` / `beads` only if `.beads/` already exists).

## Stage 2: UI Foundation & RTL Tokens (Skip if No UI)

1. **Web Baseline**: Check `modern-web-guidance` for modern HTML/CSS/DOM/a11y primitives.
2. **Tokens & RTL**:
   - For Persian/Arabic/Hebrew UI, verify RTL safety first and flag `caveats` layouts:
     ```bash
     python3 "$HOME/.gemini/config/plugins/ui-ux-pro-max/skills/ui-ux-pro-max/scripts/search.py" "<product>" --domain style --rtl
     ```
   - Persist project tokens once:
     ```bash
     python3 "$HOME/.gemini/config/plugins/ui-ux-pro-max/skills/ui-ux-pro-max/scripts/search.py" "<product> <keywords>" --design-system --persist --tokens css -p "<Project>" --output-dir "<project-root>"
     ```
3. **Primitives**: Never hand-roll dialogs, toasts, drawers, or command menus. Use established primitives or recommend `/pick-ui-library` or `/prototype` to the user.

## Stage 3: Vertical-Slice Implementation

1. **Narrow Scope × Complete Plumbing (`ponytail` + `pragmatic-intuition`)**: Keep horizontal scope minimal (stdlib/repo helpers first, zero speculative abstractions), while closing all 5 unspoken vertical gaps (idiom match, caller blast-radius, runtime/race defense, and all 4 UI states: loading, empty, error, synced).
2. **Targeted TDD (`test-driven-development`)**: Write failing tests **first** for auth/security, money/billing, parsers, state machines, and bug fixes.
3. **Motion Craft**: Apply `emil-design-eng` (and `animate`, `choreograph`, `gestures`, `animate-expo`, `mobile-native`) only where motion clarifies spatial/state changes (composite-only properties; overrides GSAP presets).
4. **Parallelism**: Fan out independent modules with zero shared mutable state via `dispatching-parallel-agents` / `subagent-driven-development` (or recommend `/teamwork`).

## Stage 4: Verification & Handoff

1. **Hard Checks**: Run build, typecheck, lint, and tests (auto-compressed by the plugin's `rtk` hook). On failure, stop and run `systematic-debugging`.
2. **Live UI Audit** (when UI exists): Start the local server, verify visual/RTL/console state via the built-in `browser` subagent, and stress-test worst-case/Persian inputs with `break-ui`. Point the user to `/review-animations` or `/learn-taste` when helpful.
3. **Final Gate (`ponytail-review` + `verification-before-completion`)**: Audit your own diff ruthlessly to strip dead code/bloat, persist durable decisions in `memory-mcp_memory-graph`, and report fresh command output plus 1-2 lines on residual risks.

## Common Mistakes

| Mistake | Fix |
| :--- | :--- |
| Rubber-stamping flawed or bloated specs | Push back bluntly with evidence and simpler alternatives before coding. |
| Pre-loading 10+ skills upfront | Load only the skill needed for the active stage. |
| Auto-invoking `ask-emil`, `pick-ui-library`, `prototype`, `review-animations`, `learn-taste` | Disabled for models (`disable-model-invocation: true`); recommend as `/slash` commands instead. |
| Confusing `ponytail` with happy-path laziness | Cut unrequested *features*, never cut loading/error states, race guards, or caller updates. |
