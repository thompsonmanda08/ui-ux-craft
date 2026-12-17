---
name: ui-ux-craft
description: Design, build, redesign, audit and polish user interfaces with real UX rigor, not just good looks. Use whenever the user asks for a UI, screen, page, landing page, dashboard, admin console, form, flow, onboarding, component, design system, design tokens, mockup or frontend that people will actually use, or asks to review, critique, audit, fix, improve or "make it look better or more professional", or says a UI looks generic, templated or AI-made. Also use for usability, accessibility (WCAG), responsive layout, empty/loading/error states, microcopy, dark mode, and mobile-first or low-bandwidth design. Covers React, Next.js, Tailwind, shadcn/ui, Vue, Svelte and plain HTML/CSS. Prefer this over ad-hoc styling whenever interface quality matters, even if the user never says "UX".
license: MIT
---

# UI/UX Craft

A good interface comes from five decisions made in order: the right problem, a clear structure, a coherent visual system, complete states, and verification on a real render. Most weak generated UI skips straight to decoration. It looks fine in the happy-path screenshot and falls apart on a slow phone, an empty list, a validation error, a long name or a keyboard. This skill makes those decisions deliberate and then checks them with measurements instead of trusting taste.

Taste here means decisions you can defend. Every choice (a type size, a colour, a button position) needs a reason tied to the user, the task or the context.

## 1. Pick the mode

| The user wants | Mode | Do this |
|---|---|---|
| Something new (page, app, flow, component) | **Build** | Steps 1 to 7 |
| An existing UI made better | **Redesign** | Audit and measure the current UI first (step 6) and show the numbered findings; when the user is there to answer, wait for them to pick which to fix. Then steps 2 to 7 on those only; report before and after |
| A review or critique | **Audit** | Run the scripts, score with `references/audit-rubric.md`, report findings as `file:line`, ranked. Do not edit unless asked. For a diff or PR, also check drift (a new button style, colour or spacing value the system does not have, a hand-rolled copy of an existing component) and state regressions (a loading, empty or error case the old code had), and give a blocking or non-blocking verdict per file |
| "Make it feel finished" | **Polish** | Steps 4 and 6: states, spacing, type, motion, copy, accessibility, stress test |
| Options or a direction | **Explore** | Produce two or three genuinely different directions (different structure, not colour swaps), state each trade-off, recommend one |
| Tokens, components, consistency | **System** | Step 3 in depth: `scripts/make_tokens.py`, then a component inventory and `DESIGN.md` |

**Match ambition to the surface.** A page that has to persuade (landing, marketing, launch) earns a bold, specific direction. A screen people operate every day (dashboard, admin, form, settings) earns calm density, speed and predictability. Documentation earns readability above all.

**Existing work wins.** If the project has a `DESIGN.md`, tokens, a Tailwind theme or a component library, read them first and extend them. A second visual language inside one product is a defect, not a design choice.

## 2. The workflow

### Step 1. Frame (before any code)
Answer these from the request and the codebase. Ask the user only for what you cannot infer, and ask once. If you cannot ask, state your assumptions at the top of the answer so they are cheap to correct.

1. **Who** uses it, how skilled, how often (expert daily user or first-time visitor)?
2. **Job to be done**: the one thing a person must accomplish. Everything else is secondary.
3. **Context**: device, screen size, network quality, languages, environment, shared or personal device.
4. **Success signal**: what would you measure (completion, time, errors, conversion)?
5. **Constraints**: stack, brand, existing design system, accessibility level, performance budget.

Context is where generic UI goes wrong. Read `references/real-world-constraints.md` whenever the audience may be mobile-first, on slow or metered data, multilingual, or handling money, identity or public services.

### Step 2. Structure before style
Define flow and hierarchy in plain text before visuals: the screen inventory, the primary action on each screen, the information order, and how people move between screens. A screen with two primary actions has none. See `references/ux-foundations.md` for heuristics, navigation choice, flow design and the trade-off order.

### Step 3. Commit to a direction, then tokens, then DESIGN.md
1. Write a one-sentence design thesis ("calm, dense, trustworthy tool for staff who use it all day") and derive choices from it. Commit: a distinctive, coherent direction beats a safe average, and a restrained product UI is a legitimate direction. Do not mix aesthetics. See `references/visual-design.md`.
   Then test it against the default: write down the layout, palette and type you would produce for any similar brief, change the parts that would make this product interchangeable with a competitor, and say what changed.
2. Define tokens before components. With a brand colour and no existing system, run `python scripts/make_tokens.py --brand "#hex" --out <dir>`; it writes `tokens.css` and `tokens.json` with light and dark themes and refuses to write anything that fails WCAG contrast.
3. Record decisions in the project's `DESIGN.md` (template in `assets/DESIGN.template.md`): thesis, tokens, component rules, page overrides, and a "do not repeat" list. This is how the design stays consistent across pages, sessions and contributors. Update it when a decision changes.

### Step 4. Design every state, not just the happy path
For each screen and component decide: ideal, empty (first use, no results, cleared), loading, partial, error, offline, disabled, success. Patterns for forms, tables, dashboards, search, overlays and destructive actions are in `references/states-and-patterns.md`. Words are interface: `references/copy-and-microcopy.md`.

### Step 5. Build on the right foundations
- Semantic HTML first (`button`, `a`, `label`, `nav`, `main`, `table`, `dialog`). Native elements bring keyboard and screen-reader behaviour for free; ARIA only fills gaps. See `references/accessibility.md`.
- Mobile-first, fluid layout, nothing that breaks at 320px.
- Tokens through variables; no magic numbers.
- Motion with a job, respecting `prefers-reduced-motion`. See `references/motion-and-interaction.md`.
- Use the project's component primitives (Radix, shadcn/ui, React Aria, MUI) for dialogs, menus, comboboxes and tabs instead of hand-rolling focus management.
- Incorrect-versus-correct code for the most common mistakes: `references/code-patterns.md`.

### Step 6. Verify on a real render (do not skip)
You cannot judge an interface by reading its code. Close the loop with measurements, then with your eyes:

1. `python scripts/audit_html.py <files>`: static checks with `file:line` output (labels, alt text, names, heading order, viewport, focus styles, reduced motion, tiny text, token discipline). Works on HTML and, best effort, JSX/TSX.
2. `python scripts/contrast.py <fg> <bg>` for any pair you chose by hand, or `--palette tokens.json` for a whole set. It suggests the nearest passing colour.
3. `python scripts/screenshot.py <url-or-file> --widths 375 768 1280` (add `--dark`): saves screenshots and measures horizontal overflow, tap targets under 24px and 44px, tiny rendered text, unnamed inputs and console errors. Then **look at the screenshots**; numbers do not judge hierarchy.
4. **Stress test** with worst-case data (60-character names, non-Latin and RTL text, zero and huge numbers, missing images, 0, 1 and 1,000 items): `references/stress-test.md`.
5. **Keyboard pass**: Tab order, visible focus, Escape closes overlays, Enter and Space activate.
6. **Score** against `references/audit-rubric.md`. Fix every P0 and P1 and re-run. Stop after three rounds or when nothing above P2 remains. Treat every script warning as a real defect unless you can defend it in one sentence. If subagents are available, have a fresh one score the result against the rubric so the work is not grading itself.

If a script cannot run (no Python, no Playwright, no browser), say so and check the code against the rubric by reading. Never report a check as done when it was not run.

### Step 7. Hand off briefly
Report the design thesis in one line, the key decisions and why, what you verified and how, known gaps, and the next best improvement. Do not recap every step.

## 3. Non-negotiables (and why)

- **One primary action per view.** Competing emphasis makes people hesitate, and hesitation is the main cost of bad UI.
- **Everything interactive works by keyboard with a visible focus indicator.** Many people depend on it some of the time: assistive tech, injury, power use.
- **Text contrast at least 4.5:1 (3:1 for large text and control boundaries), body text at least 16px, touch targets at least 44px on touch layouts and never under 24px.** These are the cheapest large wins and the ones generated UI breaks most.
- **Never communicate with colour alone.** Add an icon, a label or a pattern.
- **Every input has a visible label.** Placeholders vanish on input and usually fail contrast.
- **Acknowledge every action within about 100ms** and show progress for anything over about 400ms.
- **Errors say what happened, why, and how to fix it, next to the thing that failed, and never erase the user's input.**
- **Destructive actions are undoable first, confirmed second.** People click through "Are you sure?".
- **Real content, not lorem ipsum.** Realistic, varied, local data exposes layout problems early.
- **Consistency is usability.** The same thing looks and behaves the same everywhere.

## 4. Anti-slop checks

Stop and reconsider if you see: a default purple-to-blue gradient hero; every section centred with identical padding; cards nested in cards; a three-up icon-in-circle feature grid; emoji used as icons; glass blur or heavy shadows everywhere; a different radius on each element; five font weights; grey-on-grey text; "Get started" and "Learn more" with no specifics; a dashboard of decorative charts that supports no decision; a modal for something that should be a page; the same hero and call-to-action layout you would produce for any other brief. Also: tracked all-caps labels above every heading, 01/02/03 numbering on things that are not steps, monospace as a costume, one accent-coloured word in a headline, a coloured bar down one side of a card, and fashionable default palettes. Fixes are in `references/visual-design.md`.

The brief wins over this list. If the user asks for one of these looks, build it well; the list only steers the choices the brief leaves open.

## 5. Reference map (load only what the task needs)

| File | Read when |
|---|---|
| `references/ux-foundations.md` | Planning flows, navigation, IA, onboarding; weighing trade-offs |
| `references/visual-design.md` | Direction, type, colour, spacing, tokens, dark mode, density, layout variety |
| `references/states-and-patterns.md` | Forms, tables, dashboards, empty/loading/error, search, overlays, destructive flows, auth, checkout |
| `references/accessibility.md` | Every build; essential for forms, overlays and custom widgets |
| `references/motion-and-interaction.md` | Transitions, microinteractions, gestures, hover versus touch |
| `references/real-world-constraints.md` | Mobile-first, low bandwidth, offline, low-end devices, multilingual, finance, government, trust |
| `references/copy-and-microcopy.md` | Buttons, errors, empty states, confirmations, onboarding text |
| `references/code-patterns.md` | Writing or reviewing React, Next.js, Tailwind or HTML/CSS |
| `references/stress-test.md` | Before calling any UI finished |
| `references/audit-rubric.md` | Reviewing, scoring, or running the verify loop |
| `assets/DESIGN.template.md` | Creating the project's DESIGN.md |

## 6. Scripts

All scripts are plain Python, read-only except for the files they are asked to write, and make no network calls (`screenshot.py` opens only the URL or file you pass). Run with `--help` for options.

| Script | Purpose | Needs |
|---|---|---|
| `scripts/audit_html.py` | Static accessibility and UX lint, `file:line` findings, CI exit code | Python 3.10+ |
| `scripts/contrast.py` | WCAG contrast for a pair or a palette, with fix suggestions | Python 3.10+ |
| `scripts/make_tokens.py` | Contrast-gated design tokens (light and dark) from one brand colour | Python 3.10+ |
| `scripts/screenshot.py` | Multi-width screenshots plus measured layout problems | Playwright |

## 7. Output conventions

- Deliver working code in the project's stack. With no stack given, use one HTML file with semantic markup and CSS variables; it is the easiest to run and inspect.
- Critique specifically and in rank order: where (`file:line` or element), what is wrong, why it matters to the user, and the fix, from P0 to P3. Separate measurements ("contrast is 2.8:1") from opinions.
- When showing options, make them different directions with a stated trade-off.
- State the assumptions from Step 1 so they can be corrected cheaply.
