---
description: Fix the approved findings from the last audit, then re-verify and report before and after. Audits and waits for approval first if there is no audit.
argument-hint: "[all | 1 3 5 | P0 P1] (default: all findings from the last audit)"
---

Use the ui-ux-craft skill to fix the findings of an audit. Order is fixed: **audit, approval, fix, verify.** Never fix what the user has not seen.

Selection: $ARGUMENTS

## 1. Find the approved audit

Use the numbered findings from the last audit in this conversation. If there is none, use `ui-audit.md` at the project root if it exists and is newer than the files it covers.

- **No audit found, or it does not cover what the user asked about:** run the audit exactly as `/ui-ux-craft:audit` describes, show the numbered findings in the reply (no file), ask which to fix, and **stop. Do not edit any file in this run**, even if the user's message also said "fix all".
- **Audit found:** running this command is the approval. Fix the findings named in the selection (`all`, numbers such as `1 3 5`, or severities such as `P0 P1`). With no selection, fix all of them.

## 2. Fix

- Respect the project: `DESIGN.md`, existing tokens, components, utility classes and stack. No new library, font or palette unless a finding needs it and you say why.
- Work in finding order. Make the smallest change that fixes the root cause, once, in the shared token or component when the problem repeats.
- Keep behaviour, data flow, routes and public props unchanged. This is a UX and visual fix, not a rewrite.
- Fix only the approved findings. A new problem you notice goes into the report as a new numbered finding, unfixed.
- A fix that needs a product decision (copy, removing a feature, a new flow) is not guessed: list it under "Needs a decision".

## 3. Verify

Re-run the same scripts the audit ran, look at fresh screenshots, and do the keyboard pass. If a fix did not hold, try once more, then report it as not fixed.

## 4. Report

Write no report file. If the findings came from `ui-audit.md`, update it: mark each finding fixed, not fixed (with why), skipped or needs a decision, and record the new score. Then always explain the change in plain words. Reply with:
- score before and after;
- for each approved finding, by number:
  - **Changed:** what was changed, and the `file:line`;
  - **Before / after:** what the user saw before and sees now, in one line each (for example "answer cut off at '…' on a 375px phone" / "full answer wraps to two lines");
  - **Why it is better:** the effect on the person using it, backed by a measurement where there is one (contrast 2.8:1 to 4.7:1, tap target 32px to 44px, 0 overflow at 320px);
- new findings found while fixing (not fixed);
- what was not verified.
