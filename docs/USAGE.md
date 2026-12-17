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

### `/ui-ux-craft:audit [target]`

Finds problems and changes no code.

```text
/ui-ux-craft:audit                          # UI files changed in your git diff
/ui-ux-craft:audit src/app/checkout/        # a folder
/ui-ux-craft:audit index.html               # one file
/ui-ux-craft:audit http://localhost:3000    # a running page (needs Playwright)
/ui-ux-craft:audit diff                     # only the diff, plus drift from your design system
```

You get a score out of 100, findings ranked P0 to P3 with `file:line` and a concrete fix, and a `ui-audit.md` file at the project root.

| Severity | Meaning |
|---|---|
| P0 | Blocks the task or excludes users (no label, keyboard trap, unreadable text) |
| P1 | Major usability or accessibility failure |
| P2 | Visible quality gap (inconsistent spacing, off-scale type, missing dark `color-scheme`) |
| P3 | Polish |

### `/ui-ux-craft:restyle [target] [--only P0,P1]`

Fixes what the audit found. It reads `ui-audit.md` (or runs the audit first), fixes from P0 down, using your existing tokens and components, then re-runs the checks and reports the score before and after.

```text
/ui-ux-craft:restyle                        # fix everything in ui-audit.md
/ui-ux-craft:restyle --only P0,P1           # only the serious issues
/ui-ux-craft:restyle src/components/Card.tsx
```

What restyle will not do: change behaviour, routes, data flow or public props, or swap your stack. Fixes that need a product decision (copy, removing a feature) are listed for you, not guessed.

Typical loop: `audit`, read `ui-audit.md`, `restyle`, review the diff, commit.

### `/ui-ux-craft:stress <component> [--report-only]`

Feeds worst-case data into every dynamic slot (60-character and unbroken names, Arabic and Thai text, 0, 1 and 1,000 items, huge numbers, missing images), renders at 320, 375 and 1280px, and reports each break with its fix. It fixes them with layout rules, never by trimming data. `--report-only` stops after the report.

```text
/ui-ux-craft:stress src/components/StudentCard.tsx
/ui-ux-craft:stress http://localhost:3000/payments --report-only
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
Audit src/app/dashboard/page.tsx and write the ranked findings to ui-audit.md.
Fix every issue in ui-audit.md, then re-run the checks and show before and after.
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
