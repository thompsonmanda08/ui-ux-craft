# Developer guide

How UI/UX Craft is built, and how to change it safely. For contribution rules and the PR checklist, see [CONTRIBUTING.md](../CONTRIBUTING.md). For end-user help, see [USAGE.md](USAGE.md).

## Layout

```
.claude-plugin/marketplace.json   # Claude Code marketplace + plugin entry (source "./")
commands/                         # plugin slash commands
  audit.md                        #   /ui-ux-craft:audit
  restyle.md                      #   /ui-ux-craft:restyle
  stress.md                       #   /ui-ux-craft:stress
  tokens.md                       #   /ui-ux-craft:tokens
  explore.md                      #   /ui-ux-craft:explore
skills/ui-ux-craft/
  SKILL.md                        # loaded on every use: workflow, modes, non-negotiables (<200 lines)
  references/*.md                 # depth, loaded only when the task needs it
  scripts/*.py                    # measuring tools, stdlib only (Playwright for screenshot.py)
  assets/DESIGN.template.md       # template for a project's DESIGN.md
tests/test_scripts.py             # unittest: scripts and SKILL.md structure
tests/fixtures/                   # bad.html (must trigger rules), good.html (must stay clean)
evals/evals.json                  # with/without-skill prompts and grading method
docs/                             # USAGE.md, DEVELOPERS.md
research/                         # local-only reference material, gitignored, never committed
```

## How the pieces load

1. The agent sees only the `name` and `description` in `SKILL.md` frontmatter until a task matches. Keep the description specific; it decides when the skill fires.
2. On a match the whole `SKILL.md` loads. It points to references through the reference map; the agent reads a reference only when its row applies.
3. Scripts are run, not read. Their `--help` text is the interface the agent sees.
4. Slash commands (`commands/*.md`) are prompt files. `$ARGUMENTS` is replaced by what the user typed. `${CLAUDE_PLUGIN_ROOT}` points at the installed plugin, so commands can reach `skills/ui-ux-craft/scripts/`. Commands exist only in the Claude Code plugin install; keep them thin and put the real rules in the skill so every agent gets them.

## The audit → restyle flow

Users see this flow in the README and `docs/USAGE.md`. Any change to `audit`, `restyle` or `stress` must keep it.

```text
1. /ui-ux-craft:audit <target>    reports numbered findings in the chat; edits nothing, writes no file
2. user reads the findings
3. /ui-ux-craft:restyle 1 3 5     the selection is the approval (or: all, P0 P1)
4. restyle fixes, re-verifies, and explains each fix
5. user reviews the diff and commits
```

### Rules each command must keep

| Rule | Where it lives | Why |
|---|---|---|
| Audit never edits source, even when the same message says "fix" | `commands/audit.md` | People must see the issues before anything changes |
| Audit writes `ui-audit.md` only with `--save` | `commands/audit.md` | A report file left in the project is clutter nobody asked for |
| Restyle with no audit audits, shows the findings and stops without editing | `commands/restyle.md` step 1 | Keeps the approval step when someone calls restyle first, or types both commands in one message (only the last one runs) |
| Restyle reads findings from the last audit in the conversation, then a saved `ui-audit.md` | `commands/restyle.md` step 1 | The default path writes no file; `--save` covers later sessions |
| Restyle fixes only the selection; new problems become new findings, unfixed | `commands/restyle.md` step 2 | No changes the user did not approve |
| Restyle explains each fix: what changed (`file:line`), before and after, why it is better, with a measurement where there is one | `commands/restyle.md` step 4 | The user can judge a fix without reading the diff |
| Stress reports and asks first; `--fix` skips the question | `commands/stress.md` step 5 | Same order as audit and restyle |
| Redesign mode shows numbered findings and waits when the user can answer | `SKILL.md` mode table | Same flow for agents without slash commands |

### Report shape

Restyle and later sessions parse what audit writes, so keep this shape stable:

- the score out of 100 and a blocking or non-blocking verdict;
- findings numbered across severities (P0 to P3), each with location (`file:line` or element), problem with a concrete case, fix, and the cost of skipping it;
- a "Measured" section (scripts that ran, raw counts) and a "Not checked" line;
- the closing question: which findings to fix (`fix all`, `fix 1 3 5`, `fix P0 P1`).

When the findings came from a saved `ui-audit.md`, restyle updates it: each finding is marked fixed, not fixed (with why), skipped or needs a decision, and the new score is recorded.

## Scripts

| Script | Entry | Notes |
|---|---|---|
| `audit_html.py` | `Auditor` (an `HTMLParser`) collects findings; `finish(raw)` runs whole-file CSS checks | Rule = stable id + severity + message. Exit code from `--fail-on` (default P1). |
| `contrast.py` | `parse`, `luminance`, `ratio`, `suggest` | WCAG 2.x ratio. Rejects colours with alpha, since the ratio depends on the backdrop. |
| `make_tokens.py` | `main` | Builds ramps and role tokens, imports `ratio` from `contrast.py` and gates every pair (`solve` walks lightness until a pair passes). Writes nothing if any pair fails. Emits `color-scheme` per theme. |
| `screenshot.py` | `main` | Playwright. Measures overflow, small targets, tiny text, unnamed inputs, console errors. |

Rules for scripts: standard library only, no network, no telemetry, readable in a few minutes, honest `--help`.

### Adding a command

1. Add `commands/<name>.md` with `description` and `argument-hint` frontmatter and `$ARGUMENTS` in the body.
2. Point it at the skill's mode, references and scripts (`${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-craft/...`); do not restate rules that live in the skill.
3. Add its file name to `test_commands_have_frontmatter`, and list it in README, `docs/USAGE.md` and the layout above.

### Adding a lint rule

1. Add the check in `audit_html.py` with a new rule id, a severity and a message that says what to do.
2. Add triggering markup to `tests/fixtures/bad.html`; keep `good.html` clean.
3. Assert it in `tests/test_scripts.py`. For whole-file CSS rules, test the positive and the negative case.
4. Mention it in `references/audit-rubric.md` if it maps to a rubric item, and in `CHANGELOG.md`.

A noisy rule teaches people to ignore the linter. When unsure, lower the severity.

### Adding or changing guidance

- Put depth in a reference, not in `SKILL.md`. A new reference file needs a row in the reference map; the structure test fails otherwise.
- Explain why, give numbers, show incorrect and correct code.
- Write in your own words. Material in `research/` is for ideas only; never copy its text or images.

## Tests

```bash
python -m unittest discover tests -v
```

- `AuditHtml`: bad fixture triggers the expected rules, good fixture is clean, plus targeted cases.
- `Contrast`, `MakeTokens`: known ratios, the gate, the generated `color-scheme`.
- `Screenshot`: skipped when Playwright is not installed.
- `SkillStructure`: frontmatter, `SKILL.md` under 200 lines, every linked path exists, every reference is in the map.

CI (`.github/workflows/ci.yml`) runs the same command on Python 3.10 and the latest 3.x for every push to `main` and every PR.

## Evals

`evals/evals.json` holds realistic prompts and the grading method. Run each prompt with and without the skill (fresh sessions), grade both outputs against the listed criteria, and record the result in the PR. Do this for changes to the workflow, the non-negotiables or a command; script-only changes need only the unit tests.

## Trying a change locally

```bash
# as a plugin, from your clone
/plugin marketplace add /path/to/ui-ux-craft
/plugin install ui-ux-craft@ui-ux-craft
# after edits
/plugin marketplace update ui-ux-craft
```

Or copy `skills/ui-ux-craft` into a test project's `.claude/skills/` (this route has no slash commands).

## Releasing

1. Move the `Unreleased` notes in `CHANGELOG.md` under a version heading.
2. Bump `version` in `.claude-plugin/marketplace.json`.
3. Tag `vX.Y.Z`, and attach a zip of `skills/ui-ux-craft` named `ui-ux-craft.skill` to the GitHub release for claude.ai uploads.
