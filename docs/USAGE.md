# How to use UI/UX Craft

This guide is for people using the skill in their projects. To change the skill itself, read [DEVELOPERS.md](DEVELOPERS.md).

## 1. Install

| Agent | Command | Slash commands? |
|---|---|---|
| Claude Code (plugin) | `/plugin marketplace add thompsonmanda08/ui-ux-craft` then `/plugin install ui-ux-craft@ui-ux-craft` | Yes |
| Any Agent Skills agent | `npx skills add thompsonmanda08/ui-ux-craft --skill ui-ux-craft` | No, ask in words |
| Manual copy | copy `skills/ui-ux-craft` into `.claude/skills/` (or your agent's skills folder) | No, ask in words |

Check it loaded: in Claude Code, type `/` and look for `ui-ux-craft`. Update later with `/plugin marketplace update ui-ux-craft`.

Optional, for rendered checks: `pip install playwright && playwright install chromium`.

## 2. Commands (Claude Code plugin)

### The flow

Fixing always follows the same order: **audit, approve, fix, verify.** Nothing in your code changes until you have seen the findings and picked which ones to fix.

```text
1. /ui-ux-craft:audit src/app/quiz/         # numbered findings in the chat, no code changed, no file written
2. read the findings                         # each has where, the problem, the fix, and what skipping it costs
3. /ui-ux-craft:restyle 1 3 5                # fix only those (or: all, P0 P1)
4. read the change report                    # per fix: what changed, before and after, why it is better
5. review the diff and commit
```

- Run one command per message. If a message has two, only the last one runs.
- Running `restyle` without an audit in the conversation makes it audit first, show the findings and stop, so you still approve before anything changes.
- Findings live in the conversation. Add `--save` to the audit to keep them in `ui-audit.md`, for sharing or for fixing in a later session.
- `stress` follows the same flow: it reports the breaks, then fixes the ones you approve. `--fix` skips the question.

### `/ui-ux-craft:audit [target] [--save]`

Finds problems and changes no code, even if your message also says "fix".

```text
/ui-ux-craft:audit                          # UI files changed in your git diff
/ui-ux-craft:audit src/app/checkout/        # a folder
/ui-ux-craft:audit http://localhost:3000    # a running page (needs Playwright)
/ui-ux-craft:audit diff                     # only the diff, plus drift from your design system
```

You get a score out of 100 and findings numbered across P0 to P3. Each has where it is, the problem with a concrete case, the smallest fix, and what skipping it costs. It ends by asking which to fix. No file is written; add `--save` to keep the report as `ui-audit.md` (for sharing, or to fix in a later session).

| Severity | Meaning |
|---|---|
| P0 | Blocks the task or excludes users (no label, keyboard trap, unreadable text) |
| P1 | Major usability or accessibility failure |
| P2 | Visible quality gap (inconsistent spacing, off-scale type, missing dark `color-scheme`) |
| P3 | Polish |

### `/ui-ux-craft:restyle [all | 1 3 5 | P0 P1]`

Fixes the findings you approve. Running it is the approval. Afterwards it explains each fix: what changed, before and after, and why it is better for the user, with measurements where there are some.

```text
/ui-ux-craft:restyle                        # fix everything from the last audit
/ui-ux-craft:restyle 1 3 5                  # only findings 1, 3 and 5
/ui-ux-craft:restyle P0 P1                  # only the serious ones
```

If there is no audit in the conversation (or saved `ui-audit.md`), restyle runs the audit, shows the findings and stops without editing. Run it again with your selection.

What restyle will not do: change behaviour, routes, data flow or public props, swap your stack, or fix something you did not approve. Problems it notices while fixing are added to the report as new findings. Fixes that need a product decision are listed, not guessed.

### `/ui-ux-craft:stress <component> [--fix]`

Feeds worst-case data into every dynamic slot (60-character and unbroken names, Arabic and Thai text, 0, 1 and 1,000 items, huge numbers, missing images), renders at 320, 375 and 1280px, and reports each numbered break with its fix, then asks which to fix. `--fix` fixes straight away. Fixes use layout rules, never trimming data, and never truncate headings, answer options or errors.

```text
/ui-ux-craft:stress src/components/StudentCard.tsx
/ui-ux-craft:stress http://localhost:3000/payments --fix
```

### `/ui-ux-craft:tokens <brand colour>`

Generates accent and neutral ramps, role tokens for light and dark, and type, spacing, radius, shadow and motion scales. Every text and control pair must pass WCAG contrast or nothing is written. It then wires the tokens into your stack and records them in `DESIGN.md`.

```text
/ui-ux-craft:tokens #0a7d32
/ui-ux-craft:tokens #1f5eff src/styles --no-dark
```

### `/ui-ux-craft:explore <brief> [--build]`

Two or three directions that differ in layout, flow and density, not just colour, each as a working prototype with its trade-off, then a recommendation. `--build` goes on to build the recommended one with every state.

```text
/ui-ux-craft:explore "onboarding for a savings group app, first-time smartphone users"
/ui-ux-craft:explore "admin dashboard for school fees" --build
```

## 3. Without slash commands

The skill activates on its own for interface work. These prompts do the same jobs:

```text
Audit src/app/dashboard/page.tsx and list the numbered findings. Do not fix yet.
Fix findings 1, 2 and 4, then re-run the checks and explain each change.
Build a mobile-first payment screen for users on mid-range Android phones with slow 4G.
Create design tokens from brand colour #0a7d32 with dark mode, and write a DESIGN.md.
Show me two different directions for the landing page before you build anything.
Stress test the StudentCard component with worst-case data and fix what breaks.
```

## 4. Run the scripts yourself

The scripts live in `skills/ui-ux-craft/scripts/` (in a plugin install, under `~/.claude/plugins/cache/`). Python 3.10+, no other dependencies except Playwright for screenshots.

```bash
python audit_html.py page.html src/App.tsx            # lint; exit 1 at P1 or worse
python audit_html.py src/**/*.tsx --fail-on P0 --json # for CI
python contrast.py "#6b7280" "#ffffff"                # one colour pair, with a fix suggestion
python contrast.py --palette design/tokens.json       # every pair in a token file
python make_tokens.py --brand "#1f5eff" --out design  # light and dark tokens, contrast-gated
python screenshot.py http://localhost:3000 --widths 375 768 1280 --dark
```

Use `audit_html.py --fail-on P1` as a CI gate so regressions fail the build.

## 5. Keep decisions: DESIGN.md

Ask the agent to "write a DESIGN.md" once. It records direction, tokens, type, spacing and component rules from `assets/DESIGN.template.md`. Audits and restyles then judge against your decisions, not the agent's taste.

## 6. Limits

- The static lint reads source; it cannot see computed styles. JSX/TSX support is best effort.
- Contrast is checked for the pairs the agent can find. Colours built at runtime may be missed.
- No tool judges hierarchy or taste. The agent must look at screenshots; if Playwright is missing it says so.
- The agent grades its own work unless a second agent reviews it. For important screens, ask for a fresh review.
