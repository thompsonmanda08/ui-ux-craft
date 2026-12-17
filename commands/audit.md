---
description: Audit UI files or a page for UX, accessibility and visual issues; reports numbered findings and changes no code
argument-hint: "[files, folder, URL or 'diff'] [--save] (default: changed UI files)"
---

Use the ui-ux-craft skill in **Audit** mode. This command reports only. **Change no source code**, even if asked in the same message to fix; fixing starts only after the user approves the findings.

Target: $ARGUMENTS
If the target is empty, audit the UI files changed in `git diff` (or the staged diff); if there are none, ask which files or URL to audit. If the target is `diff`, audit only what the diff changes and flag drift from the existing design system.

## 1. Understand first

- Read `DESIGN.md` if the project has one. Its decisions are the baseline, not your taste.
- Read the target and the shared components, tokens and styles it uses. A problem in a shared component is one finding with every place it shows, not one per page.
- Note any explicit request in the user's message (for example "never truncate answers") and audit against it first.

## 2. Measure

Run the scripts from `${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/` (if that path does not exist, use the installed skill's `scripts/` folder):
- `python audit_html.py <files>` on every HTML, JSX, TSX, Vue or Svelte file in scope;
- `python contrast.py <fg> <bg>` for hand-picked text, border and icon colour pairs;
- `python screenshot.py <url-or-file> --widths 375 768 1280` (add `--dark` for a dark theme) when the UI can be rendered. Look at the screenshots.
If a script cannot run, say so and check that area by reading. Never report a check as run when it was not.

## 3. Check before you report

Every finding needs a concrete case: this content, at this width or state, gives this result. No case, no finding. Re-read the lines to confirm. No vague worries, no taste without a reason the user would feel.

## 4. Report

Give the report in the reply. Write no files, except `ui-audit.md` at the project root when `--save` was given (for sharing, or for fixing in a later session):

- **What was audited**, in one or two sentences, and the score out of 100 from `references/audit-rubric.md`.
- Findings grouped **P0**, **P1**, **P2**, **P3** (skip empty groups), **numbered across all groups** so the user can say "fix 1, 3 and 7". Each finding:
  - **title** and location (`file:line` or element, every place it shows);
  - **Problem:** what the user sees, with the concrete case;
  - **Fix:** the smallest change that solves it, in the shared token or component when it repeats;
  - **If we skip it:** what it costs the user.
- **Measured:** which scripts ran and their raw counts, apart from judgement calls.
- **Not checked:** one line.
- **Verdict:** `Blocking: fix 1, 2 first.` or `Not blocking.`

End the reply with exactly this question, then stop:
"Which findings should I fix? Reply `fix all`, `fix 1 3 5`, or `fix P0 P1`, or run `/ui-ux-craft:restyle` with the same."
