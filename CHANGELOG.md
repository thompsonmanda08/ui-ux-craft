# Changelog

## 1.2.0

- Commands: `/ui-ux-craft:stress` (worst-case data, report and fix), `/ui-ux-craft:tokens` (contrast-checked tokens wired in and recorded in `DESIGN.md`), `/ui-ux-craft:explore` (two or three structural directions, optional `--build`)

## 1.1.0

- Plugin slash commands: `/ui-ux-craft:audit` writes ranked findings to `ui-audit.md`; `/ui-ux-craft:restyle` fixes them, re-verifies and reports before and after
- `docs/USAGE.md` (how to use) and `docs/DEVELOPERS.md` (architecture, scripts, tests, releasing)
- UI geometry rules in `visual-design.md`: line height and tracking per type step, one gap per role and `gap` over child margins, container cap with fixed gutters, `minmax(0, 1fr)` and auto-fit card lists, nested radius including borders, a two-layer shadow system with one light source, icon grid and stroke rules, image ratios and crops, optical corrections, and dark mode elevation, accents and `color-scheme`
- KPI row and breadcrumb rules; layout traps (`100%` height, `100vh`, z-index escalation, `@layer`) in `code-patterns.md`; drift and state-regression checks for diff reviews
- `audit_html.py` flags a dark theme without `color-scheme`; `make_tokens.py` now emits it

## 1.0.0

First public release.

- Skill workflow with six modes: Build, Redesign, Audit, Polish, Explore, System
- Ten reference guides: UX foundations, visual design, states and patterns, accessibility, motion, real-world constraints, microcopy, code patterns, stress testing, audit rubric
- Four scripts: static UI lint, contrast checker, contrast-gated token generator, multi-width screenshot and layout measurement
- `DESIGN.md` template for persistent design decisions
- `evals/evals.json`: four prompts and a blind with/without method. In the first run the skill won all four pairs (168 to 122 of 200), mostly on states, error handling and robustness; the judge could tell the two styles apart, so treat it as indicative
