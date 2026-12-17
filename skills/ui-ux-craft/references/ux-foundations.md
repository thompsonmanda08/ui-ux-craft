# UX Foundations

Contents: trade-off order · heuristics that matter · laws worth using · flows · navigation · IA · onboarding · decisions and defaults

## Trade-off order
When goals conflict, resolve in this order. It prevents beautiful-but-broken results.
1. **Works**: the task can be completed, on the user's real device and network.
2. **Reliable and safe**: no data loss, no accidental destruction, errors recoverable.
3. **Understandable**: a first-time user can tell what it is and what to do next.
4. **Efficient**: fewer steps and less effort for frequent tasks.
5. **Pleasant**: visual polish, delight, personality.

Delight never buys back a failure higher up the list.

## Heuristics that catch most real problems (Nielsen, condensed)
1. **Visibility of status**: always show what is happening (loading, saved, syncing, step 2 of 4).
2. **Match the real world**: use the user's words, not database or internal terms.
3. **Control and freedom**: undo, cancel, back, escape hatches. Never trap.
4. **Consistency**: same action, same look, same place, same word.
5. **Error prevention**: constrain inputs, sensible defaults, confirm only the irreversible.
6. **Recognition over recall**: show options; do not make people remember.
7. **Flexibility**: shortcuts and bulk actions for experts, clear paths for novices.
8. **Minimalism**: every extra element competes with the important ones.
9. **Error recovery**: plain-language errors with a fix.
10. **Help**: contextual, short, searchable; best case is not needing it.

## Laws worth using (and their practical meaning)
- **Hick**: more choices means slower decisions. Group, default, and progressively disclose; do not delete needed options.
- **Fitts**: big, close targets are faster. Primary actions get size; destructive ones get distance. Edges and corners are easy on desktop; thumbs reach the lower middle on phones.
- **Jakob**: people expect your product to work like others they use. Put the logo top-left linking home, search where it is expected, standard icons. Be novel only where novelty pays.
- **Doherty threshold**: responses under about 400ms feel instant; above that, show progress. Above 10s, offer cancel and background work.
- **Miller (loosely)**: chunk information into groups, but do not apply "7 plus or minus 2" as a rule for menu length.
- **Postel**: be liberal in what you accept (spaces in phone numbers, mixed case emails), strict in what you output.
- **Tesler**: complexity cannot be removed, only moved. Decide whether the system or the user carries it, and prefer the system.
- **Peak-end**: people judge an experience by its peak and its end. Make success and completion screens good.
- **Proximity and similarity** (Gestalt): related things sit together and look alike. Spacing does more grouping work than borders do.

## Designing flows
1. **Write the happy path as verbs**: "Find course, Preview, Enrol, Pay, Start lesson." Each step is a screen or a state.
2. **Count the steps and fields.** Remove, merge, defer or prefill every one you can. Ask for information at the moment it is needed, not before (progressive profiling).
3. **Add the unhappy paths**: wrong input, no network, session expiry, back button, refresh mid-flow, duplicate submission, abandoned and resumed. Decide the behaviour for each.
4. **Make progress visible** in multi-step flows: step count or labelled stepper; allow back without data loss; save drafts for anything long.
5. **End with a clear outcome and next step**: confirmation, receipt or reference number, what happens next, and one obvious follow-up action.
6. **Default smartly**: preselect the common case, remember previous choices, infer locale, currency and timezone.

## Navigation: choose by content shape
| Situation | Pattern |
|---|---|
| 2 to 5 equal top-level destinations on mobile | Bottom tab bar (label every icon) |
| 5 to 9 destinations, desktop, app-like | Persistent left sidebar, collapsible, grouped |
| Content site, few sections | Top nav; collapse to a menu on mobile |
| Deep hierarchy | Sidebar plus breadcrumbs; show current location. Breadcrumbs: every crumb but the last is a link; the last names this page, matches its title and is not styled as a link; past about four levels fold the middle into one menu but keep the first level and the last two; on phones show one "Back to <parent>" link at least 44px tall |
| Large catalogue | Search first, then filters, then browse |
| Occasional or secondary links | Footer, or an overflow menu |

Rules: show where the user is (active state), keep primary navigation stable between pages, never hide the primary navigation behind an unlabelled icon alone on desktop, and avoid more than two levels in a visible menu.

## Information architecture
- Group by the user's mental model (tasks and objects they name), not by your org chart or database tables. If unsure, do a quick card sort from real content or support tickets.
- Label with specific nouns and verbs ("Invoices", "Add student"), not clever or generic ones ("Hub", "Manage").
- Put frequent and critical things first; rare and risky things deeper.
- Provide at least two routes to important content (navigation and search, or a dashboard shortcut).

## Onboarding and first-run
- Let people see value before asking for commitment. Show the product with sample data or a quick win first; delay sign-up where possible.
- Teach by doing: contextual hints at the moment of need beat a 6-screen tour. If you tour, keep it skippable and re-findable.
- First-run empty states are onboarding: explain the value and give one primary action (see `states-and-patterns.md`).
- Reduce account friction: social or passwordless sign-in where it fits the audience, show password option, no forced complexity theatre.

## Persuasion and trust (without dark patterns)
- Be clear about cost, commitment, and what happens next, before the click.
- Make cancelling as easy as subscribing. Pre-checked opt-ins, fake urgency, confirm-shaming and hidden costs erode trust and are increasingly illegal.
- For sensitive actions (money, identity, data sharing), explain why you ask, show a review step, and give a receipt.

## Decisions and defaults cheat sheet
- Modal vs page vs inline: inline for quick edits, modal for short focused decisions that need the current context, page for anything with its own state, multiple steps or a shareable URL.
- Wizard vs single form: wizard when sections are distinct, long, or conditional; otherwise a single page with clear sections is faster.
- Table vs cards: tables for comparing and scanning many attributes; cards for heterogeneous, visual or touch-first content. On phones, convert tables to stacked rows or cards.
- Toggle vs checkbox: toggle for immediate on/off effect; checkbox when a form submit applies it.
- Dropdown vs radio: radios for 2 to 5 options so all are visible; select for more; searchable combobox for long lists.
- Confirm vs undo: undo with a toast for reversible; typed or explicit confirmation only for truly irreversible and high-impact deletes.
