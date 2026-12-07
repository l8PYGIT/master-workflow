---
name: pragmatic-intuition
description: Use when implementing vague, terse, or underspecified feature requests, wiring UI actions to backends, or modifying shared code where unspoken edge cases, callers, and UX states matter.
---

# Pragmatic Engineering Intuition (Narrow Scope, Complete Plumbing)

## Core Contract (`ponytail` × `pragmatic-intuition`)

**Never invent new rooms; always finish the plumbing in the room the user asked for.**

- **`ponytail` sets horizontal boundaries**: zero unrequested features, config knobs, future-proofing wrappers, or extra packages.
- **`pragmatic-intuition` sets vertical completeness**: a 5-line happy-path snippet that breaks on double-click, empty data, or a downstream caller is **unfinished**, not minimal.

## Pre-Code Protocol (2 Minutes, Zero Guesswork)

1. **Read 2–3 neighboring files** in the same module before writing a line. Copy the repo's exact idiom: naming, folder layout, error return/throw style, validation helpers, and UI primitives.
2. **Check for XY problems**: Ask *"What user problem does this request actually solve?"* If the literal instruction creates a security hole, race condition, data-loss path, or broken UX, flag it in 1–2 lines before coding (or apply the safe version when intent is unmistakable and note why).
3. **Trace the blast radius**: Grep all callers, types/interfaces, DB/API schemas, route handlers, mocks, and tests touching the target symbol.

## The 5 Unspoken Gaps Checklist (Fill Silently)

| Gap | What to ship without being asked | What NOT to add (`ponytail` boundary) |
| :--- | :--- | :--- |
| **1. Idiom Match** | Reuse existing project helpers, tokens, hooks, and error types. | New utility frameworks, custom wrappers, or foreign design patterns. |
| **2. Ripple Closure** | Update all broken callers, TS/Python types, exports, fixtures, and tests. | Refactoring unrelated neighboring files "while here". |
| **3. Runtime Defense** | Guard `null`/empty inputs, network errors/timeouts, double-submits/races (`AbortController` / idempotency), and resource cleanup (timers, listeners, file/DB handles). | Enterprise retry engines, custom circuit-breaker classes, or speculative caching layers. |
| **4. 4 UI States** *(UI only)* | `Loading/disabled` trigger, `Empty` state, actionable `Error` feedback, and post-mutation list/cache sync (plus RTL alignment on Persian/Arabic UI). | Unrequested animations, extra modals, settings toggles, or new icon packs. |
| **5. Edge Verification** | Test one realistic unhappy case (empty input, failed request, duplicate click, or RTL/long string) alongside the happy path. | Bloated snapshot suites testing framework internals. |

## Handoff Rule

Keep the reply crisp: state what was built, which unspoken edge cases/callers were closed, and 1–2 lines on anything intentionally left out (`ponytail` scope boundary).
