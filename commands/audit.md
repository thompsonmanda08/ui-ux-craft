---
description: Audit UI files or a page for UX, accessibility and visual issues; writes ranked findings to ui-audit.md
argument-hint: "[files, folder, URL or 'diff'] (default: changed UI files)"
---

Use the ui-ux-craft skill in **Audit** mode. Change no source code.

Target: $ARGUMENTS
If the target is empty, audit the UI files changed in `git diff` (or the staged diff); if there are none, ask which files or URL to audit. If the target is `diff`, audit only what the diff changes and flag drift from the existing design system.

Steps:

1. Read `DESIGN.md` if the project has one. Its decisions are the baseline, not your taste.
2. Run the measuring scripts from `${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/` (if that path does not exist, use the installed skill's `scripts/` folder):
   - `python audit_html.py <files>` on every HTML, JSX, TSX, Vue or Svelte file in scope.
   - `python contrast.py <fg> <bg>` for every hand-picked text, border and icon colour pair you find.
   - `python screenshot.py <url-or-file> --widths 375 768 1280` (add `--dark` if the UI has a dark theme) when a URL or HTML file can be rendered. Look at the screenshots.
   If a script cannot run, say so and check that area by reading. Never report a check as run when it was not.
3. Score against `references/audit-rubric.md`. Load other references only for the areas where you found problems.
4. Write `ui-audit.md` at the project root with:
   - the score out of 100 and a one-line verdict (blocking or not);
   - findings ranked P0 to P3, each with `file:line` (or element), what is wrong, why it matters to the user, the concrete fix, and the rule id or rubric item;
   - a "Measured" section listing which scripts ran and their raw counts, kept apart from judgement calls;
   - a "Not checked" line.
5. Reply with the score, the counts per severity, the top five findings, and: "Run `/ui-ux-craft:restyle` to fix these."
