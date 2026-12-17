# DESIGN.md

The design decisions for this project. Read this before changing any UI, and update it when a decision changes. It exists so that every contributor, human or AI agent, makes the same choices instead of re-deciding them each session.

## 1. Product frame
- **Users**: <who, skill level, how often>
- **Primary job**: <the one thing they must accomplish>
- **Context**: <devices, network, languages, environment>
- **Success signal**: <what we measure>
- **Constraints**: <stack, brand, accessibility level, performance budget>

## 2. Design thesis
<One sentence. Example: "Calm, compact and trustworthy; a tool for staff who use it all day.">

Axes: tone <calm/energetic> · density <spacious/compact> · formality <institutional/playful> · character <neutral/expressive> · temperature <cool/warm>

## 3. Tokens (source of truth: <path to tokens.css or tailwind config>)
- **Type**: <family or pairing>; scale <ratio>; body <size/line-height>; weights <list>
- **Spacing**: 4px base; scale <list>
- **Colour**: accent <hex>; neutrals <ramp>; semantic <success/warning/danger/info>; dark mode <yes/no>
- **Shape**: radius <values>; elevation <levels>; borders <rule>
- **Motion**: durations <fast/base/slow>; easing <curve>; reduced motion <behaviour>
- **Icons and imagery**: <icon set, stroke, sizes; photo or illustration style>

## 4. Layout
- Breakpoints: <list>. Max content width: <value>. Grid: <columns and gutter>.
- Navigation pattern: <mobile> / <desktop>.
- Density: <row heights, default and compact>.

## 5. Components and conventions
| Component | Rules |
|---|---|
| Button | <variants, sizes, one primary per view, loading behaviour> |
| Form field | <label above, hint, error pattern, validation timing> |
| Table / list | <alignment, pagination, mobile behaviour> |
| Dialog / drawer | <when to use each; library used> |
| Toast / banner | <when; duration; undo> |
| Empty / loading / error | <patterns and copy style> |

## 6. Voice and copy
- Tone: <description>. Sentence case. Buttons are verb + object.
- Terms we use: <glossary>. Terms we avoid: <list>.
- Formats: dates <format>, numbers <format>, currency <format>.

## 7. Accessibility and performance bar
- WCAG 2.2 AA. Text contrast 4.5:1; targets 44px on touch; visible focus; keyboard complete.
- Budgets: LCP <value>, INP <value>, CLS <value>, first-view JS <value>.

## 8. Page overrides
Only list deviations from the rules above, with the reason.
| Page or feature | Override | Why |
|---|---|---|
| <e.g. Marketing home> | <e.g. larger type scale, editorial layout> | <reason> |

## 9. Decision log
| Date | Decision | Reason |
|---|---|---|
| <YYYY-MM-DD> | <what was decided> | <why, and what was rejected> |

## 10. Do not repeat
Corrections that have already been made once. Add a line whenever a reviewer has to fix the same thing twice.
- <e.g. Never use a modal for the enrol flow; it is a page.>
