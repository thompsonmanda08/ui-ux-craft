# Accessibility (WCAG 2.2 AA, practical)

Accessibility is a quality bar for everyone: people with permanent, temporary or situational limits (broken wrist, bright sun, one hand free, slow connection, old phone). Build it in from the start; retrofitting costs far more.

Contents: the minimum bar · semantics · keyboard and focus · forms · colour and contrast · text and zoom · targets · media and motion · custom widgets · screen reader basics · testing routine

## The minimum bar (check these on every build)
1. Everything works with a keyboard alone, in a logical order, with a visible focus indicator.
2. Text contrast 4.5:1 (3:1 for large text 24px+ or 18.66px bold, and for UI component boundaries and icons that carry meaning).
3. Every input has a programmatic label; every image has appropriate alt text.
4. Headings, landmarks and lists are real elements and in a sensible order.
5. Content reflows at 320px width and at 200% zoom without horizontal scrolling or lost function.
6. Colour is never the only signal.
7. Motion respects `prefers-reduced-motion`; nothing flashes more than 3 times a second.
8. Errors are identified in text, linked to the field, and announced.
9. Page has `lang`, a unique `title`, and a viewport that allows zoom.

## Semantics
- Use native elements: `button` for actions, `a href` for navigation, `input/select/textarea` with `label`, `table` for tabular data, `ul/ol` for lists, `nav`, `main`, `header`, `footer`, `aside`, `dialog`, `details/summary`.
- One `h1` per page; headings descend without skipping levels; choose level by structure, style with CSS.
- Do not put click handlers on `div` or `span`. If unavoidable, add `role`, `tabindex="0"` and key handlers, and then reconsider.
- **First rule of ARIA**: if a native element does the job, use it. ARIA changes semantics only, not behaviour. Bad ARIA is worse than none.
- Landmarks: one `main`; label multiple `nav` regions (`aria-label="Primary"`).
- Provide a "Skip to content" link as the first focusable element on pages with repeated navigation.

## Keyboard and focus
- Tab order follows visual order. Avoid positive `tabindex`.
- **Never remove outlines without replacement.** Use `:focus-visible` with a 2px-or-thicker outline offset from the element, 3:1 contrast against adjacent colours. Focus must not be hidden behind sticky headers or banners (WCAG 2.2, 2.4.11).
- Overlays: move focus in on open, trap it inside, close on Escape, return focus to the trigger.
- After route changes or major dynamic updates, move focus to the new heading or container (single-page apps).
- Provide keyboard equivalents for pointer gestures: drag-and-drop needs a button or menu alternative (2.5.7); swipe actions need a visible control.
- Do not trigger actions on focus alone; do not change context on input unexpectedly.
- Shortcuts: single-key shortcuts must be remappable or only active on focus (2.1.4); document them.

## Forms
- `<label for>` (or wrapping label) on every control; group related controls in `fieldset` with `legend` (radio groups, address blocks).
- Required: `required` plus visible text; do not rely on a colour or asterisk alone.
- Help text and errors linked with `aria-describedby`; invalid state with `aria-invalid="true"`.
- Announce submit errors: an error summary with `role="alert"` or focus moved to it, with links to each field.
- Use `autocomplete` tokens (1.3.5) so users and password managers can fill reliably.
- Do not make users re-enter information already provided in the same flow (3.3.7). Offer accessible authentication: allow paste and password managers, do not require remembering or transcribing puzzles (3.3.8).
- Time limits: warn, allow extend, or avoid.

## Colour and contrast
- Check every pair with `scripts/contrast.py`. Include placeholder text, disabled-but-meaningful text, text on images (add a scrim), link text in body copy, chart labels, and focus rings.
- Links in running text need a non-colour cue (underline) or 3:1 contrast against surrounding text plus a focus and hover cue.
- Error, success and status need icon or text in addition to colour.
- Test in grayscale and with a colour-blindness simulation for charts and status badges.
- Support `forced-colors` (Windows high contrast): do not rely on background colours or shadows alone for boundaries; use real borders or `outline`.

## Text and zoom
- Use `rem` or `em` for type and spacing so browser font-size settings work. Never disable zoom (`user-scalable=no`, `maximum-scale=1`).
- Content must survive text spacing overrides (line-height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em) with no clipped or overlapping text, so avoid fixed heights on text containers.
- Reflow at 320 CSS px; avoid two-dimensional scrolling except for data tables, maps and similar.
- Avoid text in images. If unavoidable, provide the same text in the alt.
- Language: set `lang` on the root and on passages in other languages.

## Target size
- WCAG 2.2 AA: at least 24x24 CSS px, or adequate spacing (2.5.8). Recommended: 44x44 on touch layouts, with at least 8px between targets. The visible control can be smaller than the hit area (padding or pseudo-element).
- Place frequent actions within thumb reach on phones, avoid tiny close buttons, and make whole list rows tappable.

## Media, motion and animation
- Video: captions; audio description or a transcript where needed. No autoplay with sound; muted autoplay must be pausable.
- Provide pause, stop or hide for any moving, blinking or scrolling content lasting over 5 seconds (carousels, tickers).
- `@media (prefers-reduced-motion: reduce)`: remove parallax, large translations and auto-playing animation; keep short opacity changes and state feedback.
- Avoid scroll-hijacking and motion that depends on pointer position for essential content.

## Custom widgets (only when native is not enough)
Follow WAI-ARIA Authoring Practices patterns exactly or use a trusted library (Radix, React Aria, Headless UI, Ark):
- **Dialog**: `role="dialog"`, `aria-modal`, labelled, focus managed.
- **Tabs**: `tablist/tab/tabpanel`, arrow keys move between tabs, roving tabindex.
- **Menu button**: `aria-haspopup`, `aria-expanded`, arrow-key navigation; do not use `role="menu"` for site navigation (use a list of links, optionally in a disclosure).
- **Combobox, listbox, tree, grid**: complex; use a library.
- **Accordion**: `button` inside the heading with `aria-expanded` and `aria-controls`, or native `details`.
- **Live regions**: `role="status"` (polite) for confirmations and counts; `role="alert"` (assertive) only for urgent errors; insert text into an already-present container.
- Icon-only buttons need an accessible name (`aria-label` or visually hidden text); decorative icons get `aria-hidden="true"`.

## Alt text quick guide
- Informative image: describe the content or function in context ("Bar chart: enrolments doubled from 2023 to 2024").
- Decorative: `alt=""`.
- Linked image or icon button: describe the destination or action, not the picture.
- Complex chart: short alt plus a nearby table or text summary.

## Testing routine (about 10 minutes)
1. **Automated**: `scripts/audit_html.py`, and axe or Lighthouse where available (they find about a third of issues).
2. **Keyboard**: unplug the mouse mentally. Tab through everything; open and close every overlay; operate every control with Enter, Space and arrows as expected.
3. **Zoom and reflow**: 200% browser zoom and a 320px viewport.
4. **Contrast and grayscale**: key states (hover, focus, error, disabled).
5. **Screen reader spot check** (VoiceOver, NVDA or TalkBack): headings list, form labels, dialog announcement, error announcement.
6. **Reduced motion and dark mode**: toggle the OS settings.
Record what you checked in the handoff, and what you could not.
