---
description: Generate contrast-checked light and dark design tokens from one brand colour and record them in DESIGN.md
argument-hint: "<brand colour, e.g. #1f5eff> [output folder] [--no-dark]"
---

Use the ui-ux-craft skill in **System** mode.

Input: $ARGUMENTS
If no brand colour is given, look for one in the project's existing theme (Tailwind config, CSS variables, logo SVG); if there is none, ask for it.

1. Look at what exists first: Tailwind config, CSS variables, a theme file, `DESIGN.md`. Do not overwrite existing tokens without saying what will change.
2. Run `python ${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/make_tokens.py --brand "<colour>" --out <folder>` (default folder: `design/`; pass `--no-dark` if asked). It writes `tokens.css` and `tokens.json`, and writes nothing if any text, control or focus pair fails contrast. If it fails, report the failing pair and the nearest passing colour, then stop.
3. Re-check with `python ${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/scripts/contrast.py --palette <folder>/tokens.json`.
4. Connect the tokens to the stack: import `tokens.css` globally, or map the variables into the Tailwind theme. Keep the names; do not hard-code the values a second time.
5. Create or update `DESIGN.md` from `assets/DESIGN.template.md`: the design thesis (ask for it in one line if unknown), the tokens' path as the source of truth, the type, spacing and radius scales, and a decision log entry.
6. Reply with the files written, the contrast results, and how to switch themes (`data-theme="dark"` or the system setting).
