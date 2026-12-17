# States and Patterns

Contents: state matrix · loading · empty · error · forms · buttons · tables and data · dashboards · search and filters · overlays · destructive actions · notifications · auth and checkout

## State matrix (fill this for every screen and component)
| State | Question to answer |
|---|---|
| Ideal | Does it look right with typical data? |
| Empty: first use | What is this, why care, what is the one first action? |
| Empty: no results | Why nothing, and how to widen or reset? |
| Empty: cleared or done | Is "all done" celebrated or at least acknowledged? |
| Loading: initial | Skeleton or spinner? Is layout stable? |
| Loading: refresh or more | Does existing content stay visible? |
| Partial | What if one section fails and others load? |
| Error: recoverable | What happened, why, what can I do, retry? |
| Error: fatal | Where do I go, is my work safe, how do I reach support? |
| Offline or slow | Is it clear, can I keep working, will it sync? |
| Disabled | Why is it disabled? (tooltip or helper text) |
| Success | Did it work, what changed, what next? |
| Extreme content | 1 character, 200 characters, no image, 10,000 rows, RTL, large numbers |

## Loading
- Under about 400ms: no indicator needed, but still disable the trigger to prevent double submission.
- 400ms to 2s: spinner on the control or inline progress. 2s+ for page content: skeleton shaped like the final layout (no layout shift).
- Known duration or steps: determinate progress bar with text ("Uploading 3 of 8").
- Over about 10s: explain what is happening, allow cancel or background.
- Keep stale content visible while refreshing, and mark it as refreshing rather than blanking the screen.
- Optimistic updates for low-risk actions (like, reorder, toggle) with rollback and a clear error on failure.

## Empty states
Three jobs: explain, orient, and give a next step.
- **First-use**: one sentence of value, one primary action ("Add your first student"), optionally an example or import option. An illustration is welcome only if it helps.
- **No results**: echo the query, suggest fixes (check spelling, remove filters), offer a "Clear filters" button.
- **User-cleared**: short and positive; avoid scolding.
Never leave a bare blank panel or a table with only headers.

## Errors
Anatomy: **what happened** (plain language) + **why**, if known + **what to do** + preserved input.
- Field-level errors: next to the field, linked with `aria-describedby`, red text plus icon plus words, announced to screen readers; focus the first invalid field on submit and show a summary at the top for long forms.
- Validate on blur (after the user leaves the field) and on submit; re-validate on input once an error is showing. Never validate while the user is still typing their first attempt.
- System errors: apologise briefly, give a retry, preserve the work, and offer an error reference for support. Do not show stack traces or codes alone.
- Network errors: distinguish "you are offline" from "our server failed"; queue the action when feasible.
- 404 and permission pages: say what is missing or not allowed, and offer search, home, or the way to request access.

## Forms
- **Single column**, labels above fields, grouped sections with headings. Two columns only for naturally paired short fields (city and state, first and last name).
- **Visible labels always**; placeholders only for format examples. Mark optional fields as "(optional)" rather than asterisking every required one, unless most are optional.
- **Right input types**: `type=email|tel|url|number` where semantic, `inputmode="numeric"` for codes and amounts, `autocomplete` tokens (`name`, `email`, `tel`, `one-time-code`, `street-address`), `autocapitalize` and `spellcheck` set sensibly. These make mobile forms dramatically faster.
- **Be forgiving**: accept spaces, dashes, mixed case; normalise on submit. Do not force users to match your internal format.
- **Show format and constraints up front** (password rules, accepted file types and size), not after failure. Offer show-password toggle.
- **Long forms**: split by topic, save progress, allow review before submit, show progress.
- **Buttons**: submit is a specific verb ("Create account", "Send payment"), disabled only while submitting (not preemptively, since a disabled button gives no feedback; instead validate on click and explain). Prevent double submit. Keep primary on the side where the flow continues (usually right or full width on mobile); secondary is quieter.
- **Reduce typing**: pickers for dates only if the format is ambiguous; text input with a format hint is often faster. Address, phone and country lookups where available.
- Never block paste into password or confirmation fields.

## Buttons and links
- Hierarchy: one primary (filled), secondary (outline or tonal), tertiary (text). Destructive uses danger colour but is not primary unless it is the point of the screen.
- Links navigate; buttons act. Do not use a link styled as a button for actions, or the reverse.
- Hit area at least 44px on touch layouts (24px minimum on dense desktop), with at least 8px between neighbouring targets.
- States: default, hover, focus-visible, active, loading, disabled. All must be distinguishable and meet contrast.
- Button text is a verb phrase, specific, 1 to 3 words. See `copy-and-microcopy.md`.

## Tables and data
- Left-align text, right-align numbers (tabular figures), align headers with their column.
- Sort and filter on the columns people compare; show current sort direction; remember user preferences.
- Pagination vs infinite scroll: pagination for task-oriented lists (admin, records, anything people return to or share), infinite scroll for browsing feeds; "Load more" button as a safe middle ground. Always show total count where meaningful.
- Row density options; sticky header for long tables; sticky first column when scrolling horizontally.
- Row actions: primary action on row click; secondary in an overflow menu; bulk actions appear when rows are selected, with a selected count.
- **Responsive**: on phones turn each row into a stacked card with the key field as the title, or keep the table in a horizontally scrollable region with a visible hint and a sticky identifying column.
- Truncation: only for scannable labels in repeated rows (names in a list, file names), with the full value one tap or hover away; never clip silently. Never truncate text people must read to decide or answer: headings, answer options, errors, prices, terms. Let those wrap; if wrapping is too tall, step the size down one level of the type scale.
- Use real table markup (`th scope`, `caption`) so assistive tech can navigate.

## Dashboards
- Start with the decisions the viewer must make, then choose the minimum numbers and charts that inform those. Each element answers a question; title it as the question or finding.
- Top-left holds the most important metric; show change and context (vs previous period, vs target), not just a number.
- Prefer a few KPI tiles plus one or two charts and a table for detail over twelve equal widgets.
- **KPI row**: four tiles per row at most (a fifth gets skipped), one headline number per tile with the rest in the detail view, units on the value ("$48.2k", not "Revenue ($)"), and every delta names its period ("+8% vs last 7 days").
- **Colour only the outlier**: neutral deltas by default; the one number that is off gets the semantic colour. Judge by meaning, not sign: churn up 1.2% is bad, so red, while revenue up is not news. Colouring every delta green or red hides the one that matters.
- Provide date range and filter controls near the data, with clear current-selection state and an obvious reset.
- Handle empty, loading and error per widget so one failure does not blank the page.
- Charts: label axes and units, start bars at zero, direct labels, accessible colours, a table or text alternative. Load the `dataviz` skill if available.

## Search and filters
- Search is visible and reachable (top of the page or `/` shortcut); preserve the query in the URL.
- Show suggestions and recent searches for large catalogues; handle typos; show the result count.
- Filters: show applied filters as removable chips; counts per option where cheap; "Clear all". On mobile use a full-screen or bottom sheet with an explicit "Show N results" button.
- Never lose the user's scroll position or filters when going back from a detail page.

## Overlays
| Component | Use for | Requirements |
|---|---|---|
| Modal dialog | Short, focused, blocking decision | Focus trap, labelled, Escape closes, return focus to trigger, scroll lock, no stacking modals |
| Drawer or sheet | Secondary task or detail beside context; mobile filters and menus | Same as modal; swipe or button to close |
| Popover | Small contextual controls | Dismiss on Escape and outside click; not for essential content |
| Tooltip | Short label or hint for a control | Not for essential info or on touch-only; reachable by keyboard focus |
| Toast | Brief, non-blocking confirmation | Auto-dismiss 5 to 8s or persist for errors; pause on hover; `role="status"`; include Undo when relevant |
| Banner | Page-level, persistent status (offline, maintenance) | Dismissible only when safe to ignore |

Prefer native `<dialog>` or a well-tested library for focus management.

## Destructive and irreversible actions
1. Prefer **undo** (soft delete, "Undo" toast for about 8s, trash with restore).
2. If it cannot be undone, **confirm with specifics**: name the object and the consequence; label buttons with the verbs ("Delete 12 students", "Keep"), not Yes/No; make the safe choice the default focus.
3. For catastrophic actions (delete account, bulk delete production data), require typing the name, and add a cooling period or email confirmation where appropriate.
4. Separate destructive controls from frequent ones; never place Delete next to Save.

## Notifications and status
- Use the least interruptive channel that fits: inline > toast > banner > modal.
- Persistent system status (syncing, saved, offline) belongs in a stable place, such as a small indicator in the header, not repeated toasts.
- Do not notify for things the user just did themselves unless confirmation is needed (money, sending, deleting).

## Auth and checkout
- Sign-in: email or phone first, then password or code; allow password managers (`autocomplete="username"` and `current-password`), show or hide password, clear error text that does not leak account existence, "Forgot password" visible, session and device trust explained.
- Sign-up: ask for the minimum; defer profile details; show password requirements before typing.
- One-time codes: `autocomplete="one-time-code"`, `inputmode="numeric"`, auto-advance fields only if paste and backspace work; resend with a countdown.
- Checkout and payments: show the total, fees and taxes early; summary always visible; guest option; saved methods; local payment methods (mobile money, bank transfer) when relevant; explicit final review; clear success with reference and receipt; handle timeouts and "did my payment go through?" with a status check rather than a repeat charge.
