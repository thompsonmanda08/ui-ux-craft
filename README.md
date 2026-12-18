<p align="center"><img src="docs/logo.png" width="128" height="128" alt="UI/UX Craft logo: a UI card with a check mark"></p>

# UI/UX Craft: an open-source UI/UX design skill for AI coding agents

**A free agent skill that makes Claude Code, Cursor, Codex, Gemini CLI, Windsurf and other AI coding agents design, build, audit and polish user interfaces with real UX rigor: accessible, responsive, tested on a real render, and free of "AI slop".**

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-blue.svg)
![WCAG 2.2 AA](https://img.shields.io/badge/accessibility-WCAG%202.2%20AA-purple.svg)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)
![No dependencies](https://img.shields.io/badge/scripts-stdlib%20only-lightgrey.svg)
[![Buy me a coffee](https://img.shields.io/badge/buy%20me%20a-coffee-orange.svg?logo=buymeacoffee)](https://buymeacoffee.com/thompsonmanda08)

AI agents are good at producing interfaces that look fine in one screenshot and fail everywhere else: the empty list, the validation error, the 60-character name, the keyboard user, the mid-range Android phone on a slow connection. **UI/UX Craft** gives your agent a design process and a set of measuring tools, so the result is something people can actually use.

> **Help us build the best open-source UI/UX skill there is.** This project is community-driven and every rule, pattern and check can be improved. Found a UI mistake your agent keeps making? Know a better pattern? [Open a pull request](CONTRIBUTING.md). First-time contributors are welcome.

## Contents

- [What it does](#what-it-does)
- [Install](#install)
- [Usage](#usage)
- [What is inside](#what-is-inside)
- [The scripts](#the-scripts)
- [How it is different](#how-it-is-different)
- [Security](#security)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Roadmap](#roadmap)
- [License](#license)

## What it does

| Mode | Ask for | You get |
|---|---|---|
| **Build** | "Build a student enrolment flow" | A framed problem, structure before style, tokens, every state designed, verified code |
| **Redesign** | "Make this admin console better" | An audit of what exists, then targeted fixes that respect your design system |
| **Audit** | "Review this page" | A scored report (0 to 100) with numbered `file:line` findings ranked P0 to P3 and concrete fixes; nothing is changed until you pick which to fix |
| **Polish** | "Make it feel finished" | States, spacing, type, motion, microcopy, accessibility, stress test |
| **Explore** | "Show me some directions" | Two or three structurally different designs with trade-offs and a recommendation |
| **System** | "Set up our design tokens" | Contrast-gated light and dark tokens from one brand colour, plus a `DESIGN.md` |

Key ideas:

- **Process, not a style catalogue.** Frame the problem, structure the flow, commit to a direction, design every state, build, verify.
- **Measured, not guessed.** Bundled scripts check contrast, labels, focus styles, tap targets, overflow and more. The agent must look at real screenshots before it calls anything done.
- **Accessibility built in.** WCAG 2.2 AA is the baseline from the first line of code, not a clean-up step.
- **Real-world constraints.** Guidance for low-end devices, slow or metered data, offline use, multiple languages, mobile money and high-trust flows (finance, identity, government). Most design guidance ignores these; most of the world's users live with them.
- **Stress tested.** Components are fed worst-case data (long names, RTL and non-Latin text, zero and huge numbers, missing images) before they ship.
- **Consistent over time.** Decisions are written to a `DESIGN.md` so the next session, page or contributor makes the same choices.
- **Lean on context.** A short `SKILL.md` with detailed references loaded only when the task needs them.

## Install

### Claude Code (plugin marketplace)

```bash
/plugin marketplace add thompsonmanda08/ui-ux-craft
/plugin install ui-ux-craft@ui-ux-craft
```

### Any agent that supports Agent Skills (Claude Code, Cursor, Codex, Gemini CLI, Copilot, Windsurf and others)

```bash
npx skills add thompsonmanda08/ui-ux-craft --skill ui-ux-craft
```

### Manual

```bash
git clone https://github.com/thompsonmanda08/ui-ux-craft.git
# project-level (Claude Code)
mkdir -p .claude/skills && cp -r ui-ux-craft/skills/ui-ux-craft .claude/skills/
# or personal, for every project
mkdir -p ~/.claude/skills && cp -r ui-ux-craft/skills/ui-ux-craft ~/.claude/skills/
```

For other agents, copy `skills/ui-ux-craft` into that agent's skills directory (for example `.cursor/skills/`, `.agents/skills/`).

### Claude apps (claude.ai, desktop)

Download `ui-ux-craft.skill` from the [Releases](../../releases) page and upload it where you manage your skills.

### Optional: screenshots

Three of the four scripts need only Python 3.10+. The render check also needs Playwright:

```bash
pip install playwright && playwright install chromium
```

## Usage

The skill activates on its own when you ask for interface work. Example prompts:

```text
Build a mobile-first payment screen for a savings group app. Users are on mid-range
Android phones with patchy 4G.

Audit src/app/dashboard/page.tsx and give me a ranked list of UX and accessibility problems.

Create design tokens from our brand colour #0a7d32 with dark mode, and write a DESIGN.md.

Redesign this admin table so it works on a phone. Keep our existing Tailwind theme.

Stress test the StudentCard component with worst-case data and fix what breaks.

Show me two different directions for the landing page before you build anything.
```

You can also name it directly: "Use the ui-ux-craft skill to review this form."

### Slash commands (Claude Code plugin)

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

| Command | What it does |
|---|---|
| `/ui-ux-craft:audit [files, URL or diff]` | Finds issues, scores the UI out of 100, reports numbered `file:line` findings (`--save` keeps them in `ui-audit.md`), then asks which to fix. Changes no code. |
| `/ui-ux-craft:restyle [all \| 1 3 5 \| P0 P1]` | Fixes the approved findings, re-runs the checks, reports before and after. With no audit yet, it audits and stops for your approval. |
| `/ui-ux-craft:stress <component> [--fix]` | Feeds worst-case data (long, RTL, empty, huge), reports what breaks, fixes after approval. |
| `/ui-ux-craft:tokens <brand colour>` | Contrast-checked light and dark tokens wired into your stack, recorded in `DESIGN.md`. |
| `/ui-ux-craft:explore <brief> [--build]` | Two or three structurally different directions with trade-offs and a recommendation. |

Full guide: [docs/USAGE.md](docs/USAGE.md). Working on the skill itself: [docs/DEVELOPERS.md](docs/DEVELOPERS.md).

## What is inside

```
commands/
├── audit.md                       # /ui-ux-craft:audit
├── restyle.md                     # /ui-ux-craft:restyle
├── stress.md                      # /ui-ux-craft:stress
├── tokens.md                      # /ui-ux-craft:tokens
└── explore.md                     # /ui-ux-craft:explore
docs/
├── USAGE.md                       # how to use the skill and commands
└── DEVELOPERS.md                  # architecture, scripts, tests, releasing
skills/ui-ux-craft/
├── SKILL.md                       # the workflow, modes, non-negotiables, anti-slop checks
├── references/
│   ├── ux-foundations.md          # heuristics, UX laws, flows, navigation, IA, onboarding
│   ├── visual-design.md           # direction, tokens, type, spacing, colour, dark mode, layout variety
│   ├── states-and-patterns.md     # empty/loading/error, forms, tables, dashboards, overlays, checkout
│   ├── accessibility.md           # WCAG 2.2 AA in practice, widgets, testing routine
│   ├── motion-and-interaction.md  # when to animate, timing, easing, performance, touch vs hover
│   ├── real-world-constraints.md  # low bandwidth, offline, low-end devices, i18n, trust, mobile money
│   ├── copy-and-microcopy.md      # buttons, errors, empty states, confirmations
│   ├── code-patterns.md           # incorrect vs correct: React, Next.js, Tailwind, HTML/CSS
│   ├── stress-test.md             # worst-case fixtures and the layout fixes
│   └── audit-rubric.md            # 100-point scoring, severity levels, report template
├── scripts/
│   ├── audit_html.py              # static UX and accessibility lint with file:line output
│   ├── contrast.py                # WCAG contrast checker with fix suggestions
│   ├── make_tokens.py             # contrast-gated design tokens from one brand colour
│   └── screenshot.py              # multi-width screenshots plus measured layout problems
└── assets/
    └── DESIGN.template.md         # persistent design decisions for your project
```

## The scripts

They work on their own too, without any AI agent.

```bash
cd skills/ui-ux-craft/scripts

# Lint HTML or JSX/TSX. Exits 1 on P0/P1 findings, so it works in CI.
python audit_html.py ../../../tests/fixtures/bad.html
#  bad.html:3  P1  label           Form control has no label (placeholder is not a label).
#  bad.html:3  P1  img-alt         <img> has no alt attribute (use alt="" if decorative).
#  bad.html:2  P2  reduced-motion  Animations/transitions present without a prefers-reduced-motion rule.

# Check a colour pair and get the nearest passing colour.
python contrast.py "#999999" "#ffffff"
#  #999999 on #ffffff: 2.85:1  (fails AA text, fails AA large/UI)
#  Nearest passing foreground for 4.5:1 -> #757575

# Generate light and dark tokens. Nothing is written if any pair fails WCAG contrast.
python make_tokens.py --brand "#1f5eff" --out ./design
#  All 44 pairs pass. Wrote ./design/tokens.css and tokens.json

# Render at phone, tablet and desktop widths and measure real layout problems.
python screenshot.py http://localhost:3000 --widths 375 768 1280 --out ./shots
```

## How it is different

There are several good UI and UX skills, and this one learned from them. The gaps it aims to fill:

- **One coherent workflow** instead of a large catalogue to search or a long rulebook to absorb. The main file stays short and points to depth on demand.
- **Verification is part of the job.** The agent runs checks and views screenshots; it does not grade its own code by reading it.
- **Real-world constraints are first-class**: data cost, offline, low-end phones, many languages, trust in money and identity flows.
- **UX before UI**: flows, states, copy and error recovery get as much weight as colour and type.
- **Nothing to install for the core.** Plain Markdown plus small standard-library Python scripts you can read in a few minutes.

It works well alongside creative-direction skills (for bolder visual exploration) and framework-specific performance skills.

**Inspired by** the work of the wider community, including Anthropic's frontend-design skill, Vercel's Web Interface Guidelines, UI UX Pro Max, ux-skill, UI Skills, the WAI-ARIA Authoring Practices, Nielsen Norman Group's heuristics, and the design-engineering writing of many practitioners. Thank you.

## Security

Agent skills can run code, so read before you install, here and everywhere.

- The scripts use the Python standard library only (`screenshot.py` additionally uses Playwright).
- They make no network requests. `screenshot.py` opens only the URL or file you pass to it.
- They write only the files you ask for (`tokens.css`, `tokens.json`, screenshots).
- There are no install hooks, no telemetry, and no obfuscated code.

Found a problem? Please open an issue.

## FAQ

**What is an agent skill?**
A folder with a `SKILL.md` file (instructions) and optional references and scripts. Compatible AI agents load it when a task matches its description. See the [Agent Skills](https://agentskills.io) format.

**Which AI coding agents does this work with?**
Any agent that reads the Agent Skills format, including Claude Code, the Claude apps, Cursor, OpenAI Codex, Gemini CLI, GitHub Copilot and Windsurf. The content is plain Markdown, so you can also paste it into custom instructions for other tools.

**How do I make Claude Code or Cursor produce better UI?**
Install this skill, then describe who the interface is for and the context of use. The skill makes the agent frame the problem, design all states, and verify the result on a real render instead of stopping at the first plausible screen.

**Does it work with React, Next.js, Tailwind CSS and shadcn/ui?**
Yes. The principles are stack-agnostic and `references/code-patterns.md` has React, Next.js and Tailwind examples. It also covers Vue, Svelte and plain HTML/CSS projects.

**Can it audit an existing website or app for accessibility (WCAG)?**
Yes. Ask for an audit. The agent runs the static lint, contrast checks and a rendered check, then reports ranked findings. Automated checks find a portion of accessibility issues, so the skill also requires a keyboard pass and manual review.

**Can it generate a design system or design tokens?**
Yes. `make_tokens.py` produces a light and dark token set from one brand colour and refuses to write tokens that fail contrast. The skill then records decisions in a `DESIGN.md`.

**Is it free?**
Yes. MIT licensed, for personal and commercial use.

**Does it replace a designer?**
No. It raises the floor of agent-built UI and catches common mistakes. Research with real users and the judgment of a designer still matter.

## Contributing

**We want this to become the best open-source UI/UX skill available, and that takes many eyes.** Pull requests are welcome from designers, front-end engineers, accessibility specialists, UX writers, and anyone who has watched an AI agent make the same interface mistake twice.

Great first contributions:

- A UI or UX mistake your agent keeps making, written as an incorrect-versus-correct pattern
- A new lint rule for `audit_html.py`, with a test fixture
- Guidance for a stack we cover thinly (Vue, Svelte, React Native, Flutter, SwiftUI)
- Patterns from your region or industry (local payment flows, languages, RTL, regulations)
- Corrections: if a rule here is wrong or outdated, say so

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the quality bar and the five-minute setup. If this project helps you, a star helps other developers find it.

## Roadmap

- [ ] Evaluation suite comparing agent output with and without the skill
- [ ] More stack references: Vue, Svelte, React Native, Flutter, SwiftUI
- [ ] CSS-file and Tailwind-class linting in `audit_html.py`
- [ ] Token export for Tailwind v4 `@theme` and Figma variables
- [ ] Translations of the references
- [ ] Example gallery: before and after audits

Have a better idea? Open an issue or a PR.

## License

[MIT](LICENSE). Use it, fork it, improve it.

---

**Keywords:** UI/UX skill, Claude skill, Claude Code skill, agent skill, SKILL.md, AI design skill, UI design skill for AI agents, UX design skill, frontend design skill, Cursor skill, Codex skill, Gemini CLI skill, design system generator, design tokens, WCAG 2.2 accessibility audit, contrast checker, UI linter, anti AI slop, responsive design, mobile-first design, low-bandwidth design, React, Next.js, Tailwind CSS, shadcn/ui, UX audit, UI review, usability heuristics, microcopy, dark mode.
