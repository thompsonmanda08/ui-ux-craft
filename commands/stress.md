---
description: Stress test a component or screen with worst-case data and report what breaks; fixes only after approval (or with --fix)
argument-hint: "<component, file or URL> [--fix]"
---

Use the ui-ux-craft skill to stress test the UI. Follow `references/stress-test.md`.

Target: $ARGUMENTS
If the target is empty, ask which component or screen to test.

1. List every dynamic slot in the target: names, titles, descriptions, numbers, dates, images, lists, statuses.
2. Feed each slot the fixtures from `references/stress-test.md` (long and unbroken text, non-Latin and RTL text, 0, 1 and 1,000 items, huge and negative numbers, missing images and fields). Use a temporary fixture file or mocked props; never edit real data.
3. Render at 320, 375 and 1280px with `python ${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/screenshot.py <url-or-file> --widths 320 375 1280` and look at the screenshots. If it cannot render, say so and reason from the code.
4. Record each break in the report format from `references/stress-test.md`: severity, where, the input, what happened, the fix.
5. Number the breaks across severities, remove the temporary fixtures, and reply with the report. Unless `--fix` was given, end by asking which breaks to fix (`fix all`, `fix 1 3`) and **stop without editing source files**.
6. When fixing (after approval, or with `--fix`), use layout rules: `min-width: 0`, wrapping, `overflow-wrap: anywhere`, `tabular-nums`, reserved image boxes, empty states. Never trim the data. Never truncate text the user must read to decide or answer (headings, quiz or survey options, errors, prices, legal text); let it wrap, or step its size down one level. Re-render to confirm, then reply with, for each break: what changed (`file:line`), before and after in one line each, and why it is better for the person using it.
