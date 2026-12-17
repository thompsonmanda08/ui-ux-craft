# Stress Test: Break the UI Before Users Do

Layouts are usually designed with tidy sample data and then meet real data. Feed every component the worst realistic input and fix what breaks. Do this before calling any UI finished; it takes minutes and finds the bugs that screenshots hide.

## How to run it
1. List the dynamic slots in the UI: names, titles, descriptions, numbers, dates, images, lists, statuses.
2. For each slot, substitute the fixtures below (a temporary fixture file or mocked props is enough).
3. Render at 320px, 375px and 1280px (`scripts/screenshot.py --widths 320 375 1280`).
4. Record each break as: where, input that caused it, what happened, fix.
5. Fix with layout rules, not by trimming the data.

## Fixtures
| Slot | Try |
|---|---|
| Short text | empty string, a single character, whitespace only |
| Long name | `Oluwaseun Chukwuemeka Adebayo-Okonkwo`, `Wolfeschlegelsteinhausenbergerdorff` (one unbroken word), a 60-character company name |
| Long title or body | 200+ characters, a 300-word paragraph, no spaces (`aaaaaaaa…` and a long URL) |
| Non-Latin and RTL | `山田太郎`, `Владимир Петрович`, `محمد عبد الله` (with `dir="rtl"`), `Nguyễn Thị Hồng Nhung`, emoji and combining marks `é ñ ü 👩🏾‍💻` |
| Numbers | `0`, `-1`, `0.001`, `999,999,999.99`, `1e12`, a 15-digit ID, percentages over 100 and negative |
| Currency | `K 12,500,000.00`, `USD 0.00`, negative balances, very long amounts in narrow columns |
| Dates and time | missing date, far past and future, different locale formats, midnight and timezone boundaries, "just now" and "3 years ago" |
| Images | missing (404), very tall, very wide, tiny, transparent, slow to load, wrong aspect ratio |
| Lists and tables | 0 items, 1 item, 2 items (orphan layouts), 1,000 items, a row with every optional field empty, a row with every field at maximum length |
| Status and badges | the longest status label, an unknown status value, several badges at once |
| Counts | notification badge at 0, 9, 99, 1000+ |
| Forms | paste 5,000 characters, leading and trailing spaces, an email with `+` and subdomains, a phone number with spaces and country code, autofill styling |
| User state | new account with nothing, read-only permission, expired session, suspended account |
| Environment | 200% zoom, large system font, dark mode, reduced motion, offline, slow 3G, translated strings 40% longer |

## Common breaks and the layout fix
| Break | Fix |
|---|---|
| Long word pushes the page wider than the screen | `overflow-wrap: anywhere` (or `break-word`) on text containers; `min-width: 0` on flex and grid children |
| Flex child refuses to shrink, text overflows | `min-width: 0` on the flex item, then let it wrap (`overflow-wrap: anywhere`). Ellipsis (`overflow: hidden; text-overflow: ellipsis; white-space: nowrap`) only for scannable labels, never for headings, answer options or errors |
| Card heights uneven, buttons misaligned | Grid with `align-items: stretch`; push actions down with `margin-top: auto`; clamp only teaser text with `line-clamp`, with the full text one click away |
| Button label wraps or overflows | Allow wrapping with adequate padding, or shorten copy; never a fixed width |
| Image missing leaves a hole or collapses | Reserve `aspect-ratio`, background placeholder, `object-fit: cover`, an `onerror` fallback (initials or icon) |
| Number column misaligned | `text-align: right; font-variant-numeric: tabular-nums`; abbreviate large values with a full value on hover or tap |
| Table overflows on mobile | Stacked card layout, or a scroll container with a sticky first column and a visible scroll hint |
| Empty list shows a blank panel | Designed empty state (see `states-and-patterns.md`) |
| Single item in a 3-column grid looks broken | `grid-template-columns: repeat(auto-fill, minmax(…))` and a max width, or a different layout for low counts |
| RTL text misaligned, icons point the wrong way | Logical properties (`margin-inline-start`, `text-align: start`), mirror directional icons |
| Text clipped at 200% zoom | No fixed heights on text containers; use `min-height` and rem units |
| Badge count overflows its circle | Cap the display ("99+") and let the pill grow horizontally |
| Sticky header covers focused element or anchor target | `scroll-margin-top` on targets; `scroll-padding-top` on the scroller |

## Report format
```
Stress test: <component or screen>
1. [P1] Student card, 60-char name at 320px: name overflows card and causes horizontal scroll.
   Fix: min-width:0 on the flex child + overflow-wrap:anywhere. (card.tsx:42)
2. [P2] Payments table, amount 999,999,999.99: column wraps to two lines.
   Fix: tabular-nums + nowrap; abbreviate above 1M on mobile.
```
