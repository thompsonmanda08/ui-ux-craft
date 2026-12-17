# Changelog

## Unreleased

- Docs: the command flow is written out the same way in README, `docs/USAGE.md`, `docs/DEVELOPERS.md` and `CONTRIBUTING.md`:
  1. `/ui-ux-craft:audit <target>` shows numbered findings in the chat, edits nothing, writes no file (`--save` keeps `ui-audit.md`)
  2. you read the findings
  3. `/ui-ux-craft:restyle 1 3 5` fixes only those (or `all`, `P0 P1`); with no audit it audits and stops
  4. restyle re-verifies and explains each fix: what changed, before and after, why it is better
  5. you review the diff and commit
- `docs/DEVELOPERS.md`: a table of the rules each command must keep, where each lives and why
- `CONTRIBUTING.md`: how to test a command change as an installed plugin, and a checklist item for keeping the flow

## 1.4.0

- No report file by default: `/ui-ux-craft:audit` reports in the conversation and writes `ui-audit.md` only with `--save`; `/ui-ux-craft:restyle` takes the findings from the last audit in the conversation, or a saved `ui-audit.md`

## 1.3.0

- Audit, approve, fix: `/ui-ux-craft:audit` numbers its findings and asks which to fix; `/ui-ux-craft:restyle` fixes only the selection (`all`, `1 3 5`, `P0 P1`) and, with no current audit, audits and stops, and after fixing explains each change (before, after, why it is better); `/ui-ux-craft:stress` reports first and fixes after approval or with `--fix`
- Truncation only for scannable labels; headings, answer options, errors and prices wrap or step down a size, never `truncate` or `line-clamp`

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
