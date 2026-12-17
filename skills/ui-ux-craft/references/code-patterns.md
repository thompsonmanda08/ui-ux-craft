# Code Patterns: Incorrect vs Correct

Highest-impact patterns first. Examples use HTML/CSS and React with Tailwind; the ideas carry to any stack.

Contents: 1 actions and links · 2 form fields · 3 focus · 4 icon buttons · 5 touch targets · 6 text overflow · 7 images · 8 loading and errors in data components · 9 dialogs · 10 responsive tables · 11 tokens not literals · 12 component APIs · 13 motion · 14 Next.js and React specifics

## 1. Actions are buttons, navigation is links
```jsx
// Incorrect: not focusable, no keyboard, no role
<div className="btn" onClick={save}>Save</div>
<a href="#" onClick={openMenu}>Menu</a>

// Correct
<button type="button" onClick={save}>Save changes</button>
<Link href="/invoices/2041">View invoice 2041</Link>
```

## 2. Form fields: label, type, autocomplete, linked error
```jsx
// Incorrect: placeholder as label, wrong keyboard, error not associated
<input placeholder="Phone" />
{error && <span className="text-red-400">Invalid</span>}

// Correct
<div>
  <label htmlFor="phone">Phone number</label>
  <input id="phone" name="phone" type="tel" inputMode="tel" autoComplete="tel"
         aria-invalid={!!error} aria-describedby="phone-hint phone-error" />
  <p id="phone-hint">Include the country code, e.g. +260 97 1234567</p>
  {error && <p id="phone-error" role="alert">That number looks too short. Enter 9 digits after the country code.</p>}
</div>
```

## 3. Focus is styled, never removed
```css
/* Incorrect */
button:focus { outline: none; }

/* Correct */
:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
```
Tailwind: `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[--focus]`, never a bare `outline-none`.

## 4. Icon-only buttons have names
```jsx
// Incorrect
<button><XIcon /></button>

// Correct
<button type="button" aria-label="Close dialog"><XIcon aria-hidden="true" /></button>
```

## 5. Touch targets: enlarge the hit area, not necessarily the glyph
```css
.icon-btn { min-width: 44px; min-height: 44px; display: inline-grid; place-items: center; }
```
Tailwind: `min-h-11 min-w-11` on touch layouts; at least `min-h-6 min-w-6` on dense desktop.

## 6. Text must survive long content
```css
/* Incorrect: flex child cannot shrink, long names blow out the row */
.row { display: flex; } .name { white-space: nowrap; }

/* Correct */
.row { display: flex; gap: var(--space-3); }
.name { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.body { overflow-wrap: anywhere; }
```
Tailwind: `min-w-0 truncate` on the flex child; `break-words` on body text. Give truncated text a `title` or an expand affordance. Truncate only labels people scan; headings, answer options and errors wrap (`break-words`, `text-balance` on headings) and never get `truncate` or `line-clamp`.

## 7. Images reserve space and have alternatives
```jsx
// Incorrect
<img src={course.cover} />

// Correct (Next.js)
<Image src={course.cover} alt={`Cover for ${course.title}`} width={640} height={360}
       sizes="(max-width: 768px) 100vw, 33vw" className="aspect-video object-cover" />
```
Decorative images use `alt=""`. Above-the-fold hero gets `priority`; everything else lazy-loads.

## 8. Data components render every state
```jsx
// Incorrect: blank while loading, crashes or shows nothing on error and empty
return <ul>{data.map(renderRow)}</ul>;

// Correct
if (isLoading) return <RowSkeleton count={5} />;
if (error) return <ErrorPanel title="We couldn't load payments" onRetry={refetch} />;
if (data.length === 0) return <EmptyState title="No payments yet"
  body="Payments appear here after your first transaction." action={<AddPaymentButton />} />;
return <ul>{data.map(renderRow)}</ul>;
```
Skeletons match the final layout dimensions so nothing shifts when content arrives.

## 9. Dialogs use a tested primitive
```jsx
// Incorrect: a fixed div with no focus trap, no Escape, no label
{open && <div className="fixed inset-0">…</div>}

// Correct: native <dialog> with showModal(), or Radix/shadcn Dialog
<Dialog.Root open={open} onOpenChange={setOpen}>
  <Dialog.Content>
    <Dialog.Title>Delete 12 students?</Dialog.Title>
    <Dialog.Description>This removes their records and cannot be undone.</Dialog.Description>
    <button onClick={() => setOpen(false)}>Keep students</button>
    <button onClick={confirm}>Delete 12 students</button>
  </Dialog.Content>
</Dialog.Root>
```

## 10. Tables adapt on small screens
```jsx
// Incorrect: a wide table that forces the whole page to scroll sideways
// Correct option A: contained scroll with a sticky identifying column
<div className="overflow-x-auto" role="region" aria-label="Payments" tabIndex={0}>
  <table className="min-w-[640px]">…<th className="sticky left-0 bg-[--surface]">Student</th>…</table>
</div>
// Correct option B: stacked cards below md
<ul className="md:hidden">…</ul> <table className="hidden md:table">…</table>
```
Numeric cells: `text-right tabular-nums`.

## 11. Tokens, not literals
```jsx
// Incorrect
<div className="p-[13px] text-[#6b7280] rounded-[7px]" style={{ color: '#1f5eff' }} />

// Correct
<div className="p-3 text-[--text-muted] rounded-[--radius-md]" />
```
Map tokens into the Tailwind theme (`@theme` in v4, `theme.extend` in v3) so utilities like `text-muted` and `bg-surface` exist; do not scatter arbitrary values.

## 12. Component APIs: variants and composition over boolean sprawl
```jsx
// Incorrect: every new need adds a boolean; combinations become undefined
<Button primary large danger outline loading iconRight />

// Correct: explicit variants, one of each
<Button variant="danger" size="lg" loading>Delete project</Button>

// Incorrect: one component with flags for every layout
<Card showHeader showFooter headerIcon footerAlign="right" />

// Correct: compound components
<Card><Card.Header>…</Card.Header><Card.Body>…</Card.Body><Card.Footer>…</Card.Footer></Card>
```
Always forward `className`, `ref` and native props; keep native semantics (a Button renders a real `button`).

## 13. Motion that performs and can be turned off
```css
/* Incorrect: animates layout, ignores user preference */
.panel { transition: height .5s, left .5s; }

/* Correct */
.panel { transition: transform var(--dur-base) var(--ease-out), opacity var(--dur-base) var(--ease-out); }
@media (prefers-reduced-motion: reduce) { .panel { transition: opacity 1ms; } }
```
Tailwind: `motion-safe:transition-transform motion-reduce:transition-none`.

## 14. Next.js and React specifics
- Fetch on the server where possible; ship client JavaScript only for interactive parts. Avoid request waterfalls: start independent fetches together.
- Use `loading.tsx`, `error.tsx` and `not-found.tsx` per route so every route has its states.
- Lazy-load heavy client widgets (charts, editors, maps) with `next/dynamic`.
- Use `next/font` to self-host and subset fonts; limit families and weights.
- Forms: disable the submit button only while pending (`useFormStatus`), keep entered values on error, return field-level errors.
- Keep filter, sort, tab and pagination state in the URL so back, refresh and sharing work.
- On client navigation, move focus to the new page heading and update the document title.
- Virtualise very long lists; give list items stable keys.

## 15. Layout traps
```css
/* Incorrect */
.page { height: 100%; }              /* does nothing unless every ancestor has a height */
.hero { height: 100vh; }             /* hides content under the mobile URL bar */
.modal { z-index: 9999; } .tip { z-index: 99999; }   /* escalation war */
.card { margin-bottom: 24px; } .card:last-child { margin-bottom: 0; }

/* Correct */
.page { min-height: 100dvh; }
.layer { isolation: isolate; }       /* new stacking context; children use small z-index values */
:root { --z-dropdown: 10; --z-sticky: 20; --z-overlay: 30; --z-toast: 40; }
.stack { display: flex; flex-direction: column; gap: 24px; }
.center { display: grid; place-items: center; }
@layer reset, base, components, utilities;   /* order decides, not specificity or !important */
```

## 16. Bugs that survive a code read
Seen repeatedly in generated UI. Each one passed a careful read and only shows when the page runs.
- **`display` beats `hidden`.** Any author rule like `.card { display: flex }` overrides the `hidden` attribute, so "hidden" panels stay visible. Add `[hidden] { display: none !important; }` to the base styles.
- **A theme toggle that pins the theme.** Writing `data-theme` on every load stops the page following later OS changes. Only write it when the person picks a theme, and offer "System" as a choice.
- **Demo state that never moves.** A balance that does not drop after a payment, or a lockout that `reset()` clears, makes every later screen wrong. Keep state in one place and derive the display from it.
- **Demo hooks left in.** A rule such as "any email containing 'taken' fails" breaks for real users. Mark demo-only logic with one clearly named flag that is off by default.
