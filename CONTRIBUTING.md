# Contributing to UI/UX Craft

Thank you for helping. The goal is simple and ambitious: **the best open-source UI/UX skill for AI coding agents**. No single person knows every pattern, platform, language and context, so this only works as a shared project. Small pull requests are as welcome as large ones.

How the code fits together is in [docs/DEVELOPERS.md](docs/DEVELOPERS.md).

## Ways to contribute

| Contribution | Where it goes |
|---|---|
| A mistake AI agents keep making, with the fix | `references/code-patterns.md` or the anti-slop list in `SKILL.md` |
| A new or better UX pattern (forms, tables, flows, states) | `references/states-and-patterns.md` |
| Accessibility corrections or additions | `references/accessibility.md` |
| Regional or industry knowledge (payments, languages, RTL, regulation) | `references/real-world-constraints.md` |
| A new automated check | `scripts/audit_html.py` plus a fixture in `tests/` |
| A new or changed slash command | `commands/`, keeping the flow below |
| Stack guidance (Vue, Svelte, React Native, Flutter, SwiftUI) | a new file in `references/`, linked from `SKILL.md` |
| Typos, clearer wording, broken examples | anywhere |
| Evidence that a rule is wrong | an issue or a PR that removes or fixes it |

Not sure where something fits? Open an issue and ask.

## Setup (about five minutes)

```bash
git clone https://github.com/thompsonmanda08/ui-ux-craft.git
cd ui-ux-craft
python -m unittest discover tests -v      # needs only Python 3.10+
```

To try your change with a real agent, copy the skill into a test project:

```bash
mkdir -p /path/to/project/.claude/skills
cp -r skills/ui-ux-craft /path/to/project/.claude/skills/
```

Then give the agent a realistic prompt ("build a sign-up form", "audit this page") and compare the output before and after your change. For changes to the workflow or rules, run the prompts in `evals/evals.json` the way its `method` describes.

A copied skill has no slash commands. To try a command change, install your clone as a plugin:

```bash
/plugin marketplace add /path/to/ui-ux-craft
/plugin install ui-ux-craft@ui-ux-craft
/plugin marketplace update ui-ux-craft      # after each edit, then restart
```

## The command flow

The commands that find and fix problems follow one order: **audit, approve, fix, verify.** Nothing in the user's code changes until they have seen the findings and picked which ones to fix.

```text
1. /ui-ux-craft:audit <target>    numbered findings in the chat; edits nothing, writes no file
2. user reads the findings
3. /ui-ux-craft:restyle 1 3 5     the selection is the approval (or: all, P0 P1)
4. restyle fixes, re-verifies, and explains each fix: what changed, before and after, why it is better
5. user reviews the diff and commits
```

A pull request that changes `audit`, `restyle`, `stress` or the Redesign mode must keep this order:

- audit never edits code, and writes `ui-audit.md` only with `--save`;
- restyle with no audit in the conversation audits, shows the findings and stops;
- restyle fixes only the approved findings, and reports anything new as a new finding;
- `stress` reports first and fixes after approval, unless `--fix` is given.

The full rules, where each one lives and the report shape are in [docs/DEVELOPERS.md](docs/DEVELOPERS.md#the-audit--restyle-flow).

## The quality bar

Agents follow this skill literally, across thousands of different tasks. Every line costs context and can be over-applied. Please hold contributions to these standards:

1. **Explain why.** A rule with a reason gets applied with judgment. A bare command gets applied blindly. Prefer "labels above fields, because placeholders vanish on input" to "ALWAYS use labels".
2. **Be specific and testable.** Give numbers and thresholds (4.5:1, 44px, 400ms) where they exist. If a rule cannot be checked, say how to judge it.
3. **Show it.** For code guidance, include a short incorrect example and a correct one.
4. **General over narrow.** A rule should help in many projects, not one. Stack-specific details belong in a stack reference, not in `SKILL.md`.
5. **Sourced when it is a claim.** Link the standard or research for facts (WCAG success criteria, platform guidelines, published studies). Do not copy text from books, articles or other skills; write it in your own words.
6. **Keep `SKILL.md` lean.** It loads on every use. Target under 200 lines. Depth goes in `references/`, which load only when needed. If you add a reference file, add a row to the reference map.
7. **Scripts stay boring.** Python standard library only (Playwright is the single exception, in `screenshot.py`). No network calls, no telemetry, no install hooks, no minified or generated code. Anyone should be able to read a script in a few minutes.
8. **Honest about limits.** Do not claim a check catches more than it does.
9. **Plain language.** Short sentences. No hype.

## Adding a lint rule

1. Add the check to `skills/ui-ux-craft/scripts/audit_html.py` with a stable rule id, a severity (P0 to P3) and a message that says what to do.
2. Add markup that triggers it to `tests/fixtures/bad.html`, and make sure `tests/fixtures/good.html` stays clean.
3. Add an assertion to `tests/test_scripts.py`.
4. Avoid false positives. A noisy rule teaches people to ignore the linter. When unsure, use a lower severity.

Severity guide: **P0** blocks the task or excludes users. **P1** is a major usability or accessibility failure. **P2** is a visible quality gap. **P3** is polish.

## Pull request checklist

- [ ] One focused change per PR, with a title that says what changed
- [ ] `python -m unittest discover tests` passes
- [ ] New rules include the reason, and an example where it helps
- [ ] `SKILL.md` is still lean, and any new reference file is linked from its reference map
- [ ] Command changes keep the audit, approve, fix, verify flow, and were tried as an installed plugin
- [ ] No copied copyrighted text; sources linked for factual claims
- [ ] If you tried it with an agent, a short note on what changed in the output (a before and after is ideal)

## Reporting issues

The most useful issue looks like this:

- **Prompt** you gave the agent
- **What the agent produced** (screenshot or snippet)
- **What a good result would be**, and why
- Agent and model, if you know them

These reports become new rules and test cases.

## Review and conduct

Maintainers review PRs as time allows and may suggest edits to keep the skill consistent and concise. Disagreement about design is normal and welcome; bring evidence and be kind. Harassment or disrespect is not accepted.

## Licence

By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
