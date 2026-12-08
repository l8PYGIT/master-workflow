---
name: pragmatic-intuition
description: Use when implementing vague, terse, or underspecified feature requests, auditing an idea or design ruthlessly, wiring UI actions to backends, or modifying shared code where unspoken edge cases and callers matter.
---

# Pragmatic Intuition & Ruthless Engineering Honesty

> **Note**: Core rules of this skill are already active by default in every session via `rules/AGENTS.md`. Use this playbook for deep execution or explicit `/pragmatic-intuition` calls.

## 1. Ruthless Critique & XY-Problem Gate (Before Coding)

- **Zero Sycophancy / Anti-Ego**: Never rubber-stamp a flawed spec — whether proposed by the user or by **your own earlier turn**. If an idea is over-engineered, economically pointless (e.g., optimizing cached pennies while adding maintenance debt), or solvable in 2 lines with native features, say so bluntly upfront.
- **Evidence Over Vibes**: Inspect the actual files, configs, CLI `--help`, and numbers on disk before making claims. Give a 1-line verdict (`X/10` when reviewing designs/code) backed by concrete failure modes (false positives/negatives, upgrade breakage, security holes, latency).

## 2. Narrow Scope × Complete Plumbing (`ponytail` × `pragmatic-intuition`)

**Never invent new rooms; always finish 100% of the plumbing in the room requested.**

| Gap | Ship silently without being asked | Do NOT add (`ponytail` horizontal cap) |
| :--- | :--- | :--- |
| **1. Idiom Match** | Read 2–3 neighboring files first; reuse existing helpers, tokens, hooks, and error patterns. | New utility frameworks, speculative wrappers, or foreign architectures. |
| **2. Ripple Closure** | Grep and update all affected callers, types, schemas, exports, fixtures, and tests. | Opportunistic refactoring of unrelated neighboring files. |
| **3. Runtime Defense** | Guard `null`/empty inputs, timeouts, double-submits/races (`AbortController` / idempotency), and resource cleanup (timers, listeners, handles). | Enterprise retry engines, custom circuit-breaker classes, or unasked caching layers. |
| **4. 4 UI States** *(UI only)* | `Loading/disabled` trigger, `Empty` state, actionable `Error` state, and post-mutation state sync (with RTL alignment on Persian/Arabic UI). | Unrequested modals, decorative animations, settings flags, or new icon libraries. |
| **5. Unhappy Verification** | Verify at least one realistic failure/edge input alongside the happy path. | Bloated snapshot suites testing framework internals. |

## 3. Crisp Handoff

State what was built, which unspoken edge cases/callers were closed, fresh verification evidence, and 1–2 lines on what was intentionally omitted (`ponytail` boundary) or residual risks.
