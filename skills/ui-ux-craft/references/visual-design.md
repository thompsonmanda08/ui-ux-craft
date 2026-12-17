# Visual Design

Contents: design direction · tokens (copy-paste) · typography · spacing and layout · colour · dark mode · shape and depth · shadows · iconography and imagery · optical corrections · density · anti-slop list · browser-drawn parts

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
  /* shadows: same contact layer, the soft layer grows with height */
  --shadow-1: 0 1px 2px rgb(16 24 40 / .10), 0 2px 6px -2px rgb(16 24 40 / .08);
  --shadow-2: 0 1px 2px rgb(16 24 40 / .10), 0 6px 16px -4px rgb(16 24 40 / .08);
  --shadow-3: 0 1px 2px rgb(16 24 40 / .10), 0 16px 40px -8px rgb(16 24 40 / .08);
  --ease-out: cubic-bezier(.2,.8,.2,1);
  --dur-fast: 120ms; --dur-base: 200ms; --dur-slow: 320ms;
}
```
These example values are neutral defaults; replace them from the design direction and verify every text/background pair with `scripts/contrast.py`. If the project already has tokens, map to those names instead.

## Typography
- **Body 16px minimum** (never below 14px for secondary text; 12px only for legal or captions).
- **Line height falls as size rises**: about 1.5 for body, 1.4 at the next step, 1.25 to 1.3 for section headings, 1.1 for display sizes. Always unitless (`line-height: 1.5`), so it scales with the font. Body leading on a 48px heading looks loose and breaks the block apart.
- **Tracking by role, in em**: large headings (roughly 32px and up) slightly tighter, about `-0.02em`; body at 0; small all-caps labels slightly wider, about `+0.05em`. Start there and judge by eye in the actual face.
- **Measure**: 45 to 75 characters per line for reading text, about 60 as the target. `ch` is the width of "0" and differs per font, so `max-width: 60ch` can give 55 or 75 real characters: count a full line in the shipped font and adjust.
- **Scale**: use a modular scale (1.2 for dense product UI, 1.25 to 1.333 for marketing), `size = base × ratio^n`. Every size comes from it, including one step below the base for labels. Use 4 to 6 sizes in total. Ad-hoc sizes (14, 18, 21, 30) have no shared ratio and read as unplanned.
- **Weights**: two or three (regular, medium or semibold, bold). Hierarchy comes from size, weight, colour and space together, not from weight alone.
- **Pairing**: one family is often enough. If pairing, contrast structure (a serif or display face for headings with a neutral sans for UI) and never pair two similar sans faces.
- **Avoid** all-caps for long text, centre-aligned paragraphs, justified text on the web, and light grey thin text.
- **Numbers**: tabular figures (`font-variant-numeric: tabular-nums`) in tables, prices and dashboards; right-align numeric columns.
- **Fonts and performance**: system font stack for product UI is a legitimate, fast choice. For web fonts: at most two families, subset, `font-display: swap`, preload the primary file. See `real-world-constraints.md`.
- **Fluid type** for headings: `clamp(1.75rem, 1.2rem + 2vw, 3rem)`. Keep body fixed.

## Spacing and layout
- Use a 4px base with an 8px rhythm: 4, 8, 12, 16, 24, 32, 48, 64. Pick from the scale only; values in between (13px, 18px, 22px) have no token and read as noise.
- **Proximity groups**: space between related items is clearly smaller than space between groups (for example 8px from a label to its field, 24px to the next field group). Equal spacing everywhere flattens the form into one list. Do this before adding borders or cards.
- **One gap per role, repeated**: list items always share one gap, cards always share one gap. Repetition is what reads as designed; 12, 24, 16 between siblings reads as accidental.
- **The parent owns the space**: set `gap` on the flex or grid container instead of margins on the children. Child margins leave a trailing margin (padding looks 24px on top, 40px at the bottom) and collapse unpredictably.
- **Whitespace is structure.** Cramped layouts read as low quality; excessive uniform padding reads as filler. Vary spacing to express hierarchy.
- **Grid**: 12 columns on desktop (it divides into halves, thirds, quarters and sixths), 4 on mobile. Gutters stay fixed (about 16px mobile, 24px from tablet up); only the outer margins grow once the container reaches its cap. Align edges.
- **Cap the container, not the page**: `width: min(100% - 2 * var(--margin), 1200px); margin-inline: auto`. Backgrounds and bands stay full-bleed outside it. Reading and form columns are narrower (640 to 760px).
- **Columns that cannot blow up**: `grid-template-columns: repeat(12, minmax(0, 1fr))`. Plain `1fr` has an auto minimum, so a long word or a wide code block widens its column.
- **Card lists reflow without breakpoints**: `repeat(auto-fit, minmax(min(100%, 16rem), 1fr))`. The minimum card width decides how many fit; `min(100%, …)` stops overflow on narrow phones. Use it for card lists only; the page keeps its 12 columns.
- **Aligned card internals**: when card titles, bodies and buttons must line up across a row, give the cards `grid-template-rows: subgrid` spanning the parent's rows instead of fixed heights.
- **Alignment**: left-align text and labels. Align to a few strong vertical lines. Centre only short, symmetric, display content.
- **Responsive**: design mobile first; add breakpoints where content breaks, typically around 640, 768, 1024, 1280. Collapse multi-column to single, tables to cards or horizontal scroll with a visible affordance, sidebar to drawer or bottom tabs.
- **Safe areas and thumbs**: on phones, keep primary actions in the lower half; respect `env(safe-area-inset-*)`.

## Colour
- **Build from roles, not hues**: neutral ramp (about 10 steps), one brand or accent, four semantic colours (success, warning, danger, info). Most of the UI is neutral; accent is a signal, so use it for primary actions and key state.
- **60-30-10** as a rough balance: dominant neutral, secondary surfaces, accent.
- **Contrast**: text 4.5:1 (large text, meaning 24px or 18.66px bold and up, and non-text UI 3:1), including placeholder, helper and caption text, disabled-but-informative text, text over images, and links within text. Muted text is still text: mute with size and weight before colour. Check with `scripts/contrast.py`; measure, never eyeball.
- **A field border that is the only thing marking the field needs 3:1** against the surface. Most "subtle" dark-theme borders (around 2:1) fail; a filled field background can carry the boundary instead.
- **Measure the label on its fill**, not the button on the page. A bright brand fill (light teal, yellow, light blue) usually needs dark text; white on it often lands under 2:1. Darken the fill or flip the label colour.
- **State colour needs a second cue**: error is red plus icon plus message; success is green plus check plus text.
- **Semantic colour on tinted backgrounds**: use a dark shade of the hue for text on a light tint (for example `#8a1c14` on `#fdecea`), not the bright base colour.
- **Cultural meaning varies** (red as danger, white and black for mourning, green and gold). Check for the audience.
- **Charts**: use colour-blind-safe palettes, direct labels over legends where possible, and never rely on red versus green alone. If the `dataviz` skill is available, load it.
- **Gradients and effects**: use one subtle gradient at most, and only if it carries meaning (depth, brand). Avoid gradient text on body copy.

## Dark mode
Dark mode is a separate palette, not an inversion.
- Base on near-black (about `#09090b` to `#16181d`), not `#000`. Pure black leaves no darker value for inset fields and wells, and smears on some OLED screens when scrolling.
- **Elevation is lightness**: shadows barely show on dark. Each level up gets a lighter fill, a few points of lightness per step (base, then card, then popover or modal). Keep three levels at most.
- **Lighten accents used as text**: links, icons and accent-coloured text move to a lighter step of the same hue (the 400 step instead of 600 on a typical ramp). Filled buttons may keep the strong fill with white text, or use the light fill with dark text; never white on the light fill.
- Text off-white (about `#fafafa`, or 87% white) for body, a measured grey for secondary; pure white glares.
- **Tell the browser**: `:root { color-scheme: light dark }`, `color-scheme: dark` on the class or attribute that turns dark mode on, and `<meta name="color-scheme" content="light dark">` to avoid a white flash on load. Without it, native inputs, selects, checkboxes and scrollbars stay light inside a dark page. `scripts/audit_html.py` flags a dark theme without it.
- Re-check every semantic colour pair and every image or illustration.
- Support `prefers-color-scheme` and offer a manual toggle; persist the choice.

## Shape, borders and depth
- One radius family.
- **Nested corners share one centre**: inner radius = outer radius − padding − border width (24px card, 2px border, 8px padding: 14px inside). Equal radii make the gap swell at the corners. In CSS: `--r` and `--p` on the parent, `border-radius: calc(var(--r) - var(--p))` on the child.
- **Media flush with the edge** takes the card's radius (minus any border) on the touching corners only: `border-radius: 24px 24px 0 0`. A smaller radius pokes out of the corner.
- **Controls inside controls follow the same rule**: a segmented-control thumb inset 4px in a 12px track gets 8px, a switch knob matches its track.
- Prefer spacing and subtle surface contrast over borders; when you use borders, keep them low-contrast (but at least 3:1 where they define an interactive boundary such as an input).
- Two or three elevation levels at most (flat, raised, overlay).
- Interactive affordances must be visible: buttons look pressable, inputs look editable, links look like links (underline in body text).

## Shadows
- **One light source**: every shadow falls straight down (x offset 0, positive y). Mixed directions look like several lamps. Focus rings and inset shadows are not part of this.
- **Two layers**: a tight, darker contact shadow at the edge plus a larger, softer, lighter ambient one for height.
- **Higher means farther and softer**: offset and blur grow together with elevation; keep opacity roughly steady so overlays still lift off the page.
- **Negative spread on the soft layer** (`0 12px 24px -12px`) keeps the shadow under the element instead of a halo on every side.
- Ship them as the `--shadow-1/2/3` tokens above. On dark surfaces use lightness for elevation instead.

## Iconography and imagery
- One icon set, one stroke weight and one size grid. Pair icons with text labels when meaning is not universal.
- **Grid and stroke**: draw on a 24px grid with about 2px padding, measured to the outer edge of the stroke. One stroke width for the whole set (2px at 24px, round caps and joins); never mix 1.5 and 2 in one row.
- **Whole coordinates**: with an even stroke, put horizontal and vertical segments on whole pixels; half-pixel positions blur at 1x.
- **Size from the text beside it**: 16px icons with 12 to 13px text, 20px with 14 to 16px, 24px with 18px and up. No 18s or 22s. Use the set's drawing for each size instead of scaling one.
- **Hit area is not icon size**: pad the button, keep the glyph (a 20px icon plus 12px padding each side is a 44px target).
- Never use emoji as UI icons; their rendering varies by platform.
- Photos: real, specific, well-cropped, with consistent treatment. Avoid generic stock people. Always provide alt text.
- **Few ratios, one per role**: for example 1:1 avatars, 4:3 cards, 16:9 video and hero. Every card in one grid shares a ratio or the rows never line up. Keep them as tokens (`--ratio-card: 4 / 3`).
- **Reserve the box**: `aspect-ratio`, `width: 100%`, `height: auto`, plus `width` and `height` attributes on the `<img>`, so nothing below jumps when the image loads.
- **Crop, never stretch**: `object-fit: cover`. The default (`fill`) distorts; a circle forced from 16:9 into 1:1 becomes an ellipse.
- **Design for the tightest crop**: 16:9 to 1:1 loses about 44% of the width, 4:3 to 1:1 loses 25%. Keep the subject in the central half and steer the crop with the x value of `object-position`.
- Illustrations: one style, consistent palette, used to explain or comfort (empty states), not to fill space.
- Use modern formats (AVIF or WebP), responsive `srcset`, and lazy loading below the fold.

## Optical corrections
Geometric centre and visual centre differ. Fix these by measured nudges, not by eye each time:
- **Play triangle**: centred by its box it looks left-heavy. Shift it right by about one sixth of its width so its centroid sits on the centre.
- **Round next to square**: a circle as wide as a square looks smaller; make it about 10% larger (20 next to 18).
- **Icon beside a label**: centre on the cap height, not the line box. If the font sits off, nudge the icon in `em` (`translate: 0 .05em`), measured per font, never in px.
- **Changing numbers**: `font-variant-numeric: tabular-nums` so digits keep one width and neighbours do not shift (needs a font with the `tnum` feature).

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
