---
description: Stress test a component or screen with worst-case data, report what breaks, and fix it with layout rules
argument-hint: "<component, file or URL> [--report-only]"
---

Use the ui-ux-craft skill to stress test the UI. Follow `references/stress-test.md`.

Target: $ARGUMENTS
If the target is empty, ask which component or screen to test.

1. List every dynamic slot in the target: names, titles, descriptions, numbers, dates, images, lists, statuses.
2. Feed each slot the fixtures from `references/stress-test.md` (long and unbroken text, non-Latin and RTL text, 0, 1 and 1,000 items, huge and negative numbers, missing images and fields). Use a temporary fixture file or mocked props; never edit real data.
3. Render at 320, 375 and 1280px with `python ${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/screenshot.py <url-or-file> --widths 320 375 1280` and look at the screenshots. If it cannot render, say so and reason from the code.
4. Record each break in the report format from `references/stress-test.md`: severity, where, the input, what happened, the fix.
5. Unless `--report-only` was given, fix every break with layout rules (`min-width: 0`, wrapping, truncation with a full value available, `tabular-nums`, reserved image boxes, empty states), never by trimming the data. Re-render to confirm.
6. Remove the temporary fixtures, or keep them only if the project has a fixtures or stories folder and say where.
7. Reply with the report, the files changed, and anything not verified.
