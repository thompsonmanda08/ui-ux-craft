---
description: Fix every issue from the last audit (or audit first), then re-verify and report before and after
argument-hint: "[files, folder or URL] [--only P0,P1] (default: everything in ui-audit.md)"
---

Use the ui-ux-craft skill in **Redesign** and **Polish** mode to fix the findings of an audit.

Target: $ARGUMENTS

1. **Get the findings.** Read `ui-audit.md` at the project root. If it is missing, older than the files it covers, or does not cover the target, run the full audit from `/ui-ux-craft:audit` first and write `ui-audit.md`.
2. **Respect the project.** Read `DESIGN.md` and the existing tokens, components and stack. Fix with what the project already has: its tokens, its components, its utility classes. Do not introduce a new library, font or palette unless a finding needs it and you say why.
3. **Fix in severity order**, P0 first, down to P3 (or only the severities given with `--only`). For each finding:
   - make the smallest change that fixes the root cause, in the shared token or component when the problem repeats;
   - keep behaviour, data flow, routes and public props unchanged; this is a visual and UX fix, not a rewrite;
   - if a fix needs a product decision (copy, removing a feature, a new flow), do not guess: list it under "Needs a decision".
4. **Re-verify.** Re-run the same scripts the audit ran, look at fresh screenshots, and do the keyboard pass. Repeat fix and verify at most three rounds, or until nothing above P2 remains.
5. **Update `ui-audit.md`**: mark each finding fixed, skipped (with the one-sentence reason) or needs a decision, and record the new score.
6. **Reply** with the score before and after, findings fixed per severity, the files changed, anything skipped or needing a decision, and what was not verified.
