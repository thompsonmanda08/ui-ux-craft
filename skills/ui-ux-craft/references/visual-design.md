# Visual Design

Contents: design direction · tokens (copy-paste) · typography · spacing and layout · colour · dark mode · shape and depth · iconography and imagery · density · anti-slop list · browser-drawn parts

## Design direction
Define it in one sentence, then derive. Position the product on a few axes and commit:

| Axis | Ends |
|---|---|
| Tone | calm ↔ energetic |
| Density | spacious ↔ compact |
| Formality | institutional ↔ playful |
| Character | neutral/utilitarian ↔ expressive/editorial |
| Temperature | cool ↔ warm |

Examples: *Banking back-office*: calm, compact, institutional, neutral, cool. *Kids' learning app*: energetic, spacious, playful, expressive, warm. *Art marketplace*: calm, spacious, refined, editorial, warm, where imagery leads and UI recedes.

A direction becomes real through a few high-leverage choices: one typeface pairing (or one family), one accent colour used sparingly, one radius, one shadow style, one illustration or photo approach. Repeat them everywhere.

## Tokens (define before components)
```css
:root {
  /* type: 1.25 scale, 16px base */
  --text-xs: .75rem;  --text-sm: .875rem; --text-base: 1rem;
  --text-lg: 1.25rem; --text-xl: 1.5625rem; --text-2xl: 1.953rem; --text-3xl: 2.441rem;
  --leading-tight: 1.2; --leading-normal: 1.5; --leading-relaxed: 1.65;

  /* spacing: 4px base */
  --space-1: .25rem; --space-2: .5rem; --space-3: .75rem; --space-4: 1rem;
  --space-6: 1.5rem; --space-8: 2rem; --space-12: 3rem; --space-16: 4rem;

  /* colour roles, never raw hex in components */
  --bg: #fff;  --surface: #f6f7f9; --surface-raised: #fff;
  --text: #14181f; --text-muted: #4a5565; --border: #d8dde5;
  --accent: #1f5eff; --accent-hover: #174bd1; --on-accent: #fff;
  --success: #14783c; --warning: #8a5a00; --danger: #b42318; --info: #1d5fb8;
  --focus: #1f5eff;

  --radius-sm: 6px; --radius-md: 10px; --radius-lg: 16px; --radius-full: 999px;
  --shadow-sm: 0 1px 2px rgb(16 24 40 / .06);
  --shadow-md: 0 4px 12px rgb(16 24 40 / .10);
  --ease-out: cubic-bezier(.2,.8,.2,1);
  --dur-fast: 120ms; --dur-base: 200ms; --dur-slow: 320ms;
}
```
These example values are neutral defaults; replace them from the design direction and verify every text/background pair with `scripts/contrast.py`. If the project already has tokens, map to those names instead.

## Typography
- **Body 16px minimum** (never below 14px for secondary text; 12px only for legal or captions). Line-height 1.5 to 1.65 for paragraphs, 1.1 to 1.3 for headings.
- **Measure**: 45 to 75 characters per line for reading text (`max-width: 65ch`). Wide lines are the most common reason long text feels hard.
- **Scale**: use a modular scale (1.2 for dense product UI, 1.25 to 1.333 for marketing). Use 4 to 6 sizes in total.
- **Weights**: two or three (regular, medium or semibold, bold). Hierarchy comes from size, weight, colour and space together, not from weight alone.
- **Pairing**: one family is often enough. If pairing, contrast structure (a serif or display face for headings with a neutral sans for UI) and never pair two similar sans faces.
- **Avoid** all-caps for long text, centre-aligned paragraphs, justified text on the web, and light grey thin text.
- **Numbers**: tabular figures (`font-variant-numeric: tabular-nums`) in tables, prices and dashboards; right-align numeric columns.
- **Fonts and performance**: system font stack for product UI is a legitimate, fast choice. For web fonts: at most two families, subset, `font-display: swap`, preload the primary file. See `real-world-constraints.md`.
- **Fluid type** for headings: `clamp(1.75rem, 1.2rem + 2vw, 3rem)`. Keep body fixed.

## Spacing and layout
- Use a 4px base with an 8px rhythm. Pick from the scale only; random values (13px, 22px) are a smell.
- **Proximity groups**: space between related items is clearly smaller than space between groups (roughly half or less). Do this before adding borders or cards.
- **Whitespace is structure.** Cramped layouts read as low quality; excessive uniform padding reads as filler. Vary spacing to express hierarchy.
- **Grid**: 12 columns on desktop, 4 on mobile, with consistent gutters; align edges. Max content width about 1200px for apps; narrower (640 to 760px) for reading and forms.
- **Alignment**: left-align text and labels. Align to a few strong vertical lines. Centre only short, symmetric, display content.
- **Responsive**: design mobile first; add breakpoints where content breaks, typically around 640, 768, 1024, 1280. Collapse multi-column to single, tables to cards or horizontal scroll with a visible affordance, sidebar to drawer or bottom tabs.
- **Safe areas and thumbs**: on phones, keep primary actions in the lower half; respect `env(safe-area-inset-*)`.

## Colour
- **Build from roles, not hues**: neutral ramp (about 10 steps), one brand or accent, four semantic colours (success, warning, danger, info). Most of the UI is neutral; accent is a signal, so use it for primary actions and key state.
- **60-30-10** as a rough balance: dominant neutral, secondary surfaces, accent.
- **Contrast**: text 4.5:1 (large text and non-text UI 3:1), including placeholder, disabled-but-informative text, text over images, and links within text. Check with `scripts/contrast.py`.
- **State colour needs a second cue**: error is red plus icon plus message; success is green plus check plus text.
- **Semantic colour on tinted backgrounds**: use a dark shade of the hue for text on a light tint (for example `#8a1c14` on `#fdecea`), not the bright base colour.
- **Cultural meaning varies** (red as danger, white and black for mourning, green and gold). Check for the audience.
- **Charts**: use colour-blind-safe palettes, direct labels over legends where possible, and never rely on red versus green alone. If the `dataviz` skill is available, load it.
- **Gradients and effects**: use one subtle gradient at most, and only if it carries meaning (depth, brand). Avoid gradient text on body copy.

## Dark mode
Dark mode is a separate palette, not an inversion.
- Base on dark grey (about `#0f1115` to `#16181d`), not pure black, so shadows and elevation still read.
- Express elevation by lighter surfaces, not by heavier shadows.
- Desaturate and lighten the accent so it keeps contrast without vibrating.
- Text at about 87% white for body, 60% for secondary; pure white is harsh.
- Re-check every semantic colour pair and every image or illustration.
- Support `prefers-color-scheme` and offer a manual toggle; persist the choice.

## Shape, borders and depth
- One radius family. Nested radius: inner radius equals outer radius minus padding.
- Prefer spacing and subtle surface contrast over borders; when you use borders, keep them low-contrast (but at least 3:1 where they define an interactive boundary such as an input).
- Two or three elevation levels at most (flat, raised, overlay). Shadows are soft and consistent in angle.
- Interactive affordances must be visible: buttons look pressable, inputs look editable, links look like links (underline in body text).

## Iconography and imagery
- One icon set, one stroke weight and one size grid (16, 20, 24). Pair icons with text labels when meaning is not universal.
- Never use emoji as UI icons; their rendering varies by platform.
- Photos: real, specific, well-cropped, with consistent treatment. Avoid generic stock people. Always reserve space (aspect-ratio) to prevent layout shift and provide alt text.
- Illustrations: one style, consistent palette, used to explain or comfort (empty states), not to fill space.
- Use modern formats (AVIF or WebP), responsive `srcset`, and lazy loading below the fold.

## Density
Match density to expertise and task frequency. Expert tools (consoles, back-office) benefit from compact rows (32 to 40px), more data per screen, keyboard shortcuts. Consumer and first-time flows need generous spacing and larger targets. Offer a density toggle in data-heavy products. Compact never means below 24px targets.

## Layout variety
Two different briefs should not produce the same page skeleton. Choose the structure from the content and the thesis, then vary it deliberately.

| Page job | Structures to choose between |
|---|---|
| Explain a product | Product-led hero (real UI screenshot) · problem then solution narrative · single focused demo · comparison against the old way |
| Convert a visitor | Short page with one offer and one form · long-form with proof stacked by objection · pricing-first · interactive calculator or quiz as the hero |
| Showcase work (art, portfolio, catalogue) | Edge-to-edge imagery with minimal chrome · editorial grid with mixed sizes · single-item spotlight with quiet navigation |
| App home or dashboard | Task-first (what needs attention now) · status overview with drill-down · recent-items resume · empty-state onboarding checklist |
| Documentation or reference | Sidebar plus content plus on-page outline · search-first · task-based cards |

Vary at least two of these between projects: hero composition (split, stacked, full-bleed, text-only), alignment (left-led versus centred), section rhythm (alternate dense and open), grid (even, asymmetric, bento used sparingly), and where the primary action sits. Keep one deliberate break in the pattern per page; more than one reads as noise.

## Anti-slop list (and what to do instead)
| Tell | Do instead |
|---|---|
| Purple-blue gradient hero with a floating mockup | Pick a palette from the product's domain; lead with real content or product UI |
| Three icon-in-circle feature cards | A specific benefit sentence with evidence: screenshot, number, example |
| Everything centred, identical section padding | Vary rhythm; left-align content; let one section break the pattern deliberately |
| Cards inside cards inside cards | Flatten; use spacing and one surface level |
| Shadows and blur on everything | Reserve elevation for overlays and drag states |
| "Welcome back! 👋" and emoji bullets | Plain, specific language; real icons |
| Giant empty hero with a vague tagline | State what it is, for whom, and the primary action in the first screen |
| Charts with no question behind them | Start from the decision; show the figure and comparison that supports it |
| Lorem ipsum and "John Doe" | Real, varied, long and short content; local names, currency, dates |
| Rainbow of accent colours | One accent plus semantic colours |
| Small tracked all-caps label above every heading | Let the heading carry the section; add a label only where it tells the reader something new |
| 01 / 02 / 03 on items that are not a sequence | Number only real steps, ranks or counts |
| Monospace text used to look technical | Monospace only for code, IDs and figures that must align |
| One word of a headline in the accent colour or italics | Make the whole sentence strong; put the emphasis in the wording |
| Coloured stripe down one edge of a rounded card | A status label or icon, or a full border if the card needs one |
| Hard offset shadows with no blur, or an arrow glyph on every button | One depth model for the whole product; icons only where direction matters |
| The palette of the moment (cream and terracotta, near-black with one neon accent, newspaper hairlines) | Derive colour from the product's domain, audience and brand |

The brief wins over this table: if the user asks for one of these looks, build it well.

## Finish the parts the browser draws
Defaults here make a page feel unfinished. Theme `::selection`, `caret-color`, `accent-color` (native checkboxes, radios, ranges), `scrollbar-color` where scrolling regions are visible, and `text-underline-offset` on links. Use `font-variant-numeric: tabular-nums` wherever figures line up in columns or update live.
