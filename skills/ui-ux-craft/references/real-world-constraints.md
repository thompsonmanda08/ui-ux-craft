# Real-World Constraints

Most UI guidance silently assumes a fast laptop, fibre internet, one language and a patient user. Many real audiences are on mid-range or older Android phones, metered mobile data, patchy coverage, shared devices, and several languages. Designing for those conditions makes the product better for everyone. Read this when the audience is mobile-first, in emerging markets, rural or field staff, or when the product handles money, identity or government services.

Contents: find the real constraints · performance budgets · low bandwidth and data cost · offline and flaky networks · low-end devices · multilingual and localisation · plain language and low literacy · trust for money, identity and government · mobile money and payments · shared devices and privacy · environments (sun, noise, one hand)

## Find the real constraints (ask or assume explicitly)
- What devices and browsers (Android version, RAM, screen size, WebView or Chrome, Opera Mini)?
- What network (3G or 4G, intermittent, throttled, data bundles that expire)?
- What languages and scripts? Mixed-language users?
- What literacy and digital confidence?
- Where is it used (office, field, vehicle, outdoors, queue, shop counter)?
- Whose phone is it (personal, family, shared at work)?
State assumptions at the top of your answer if unknown. A reasonable default for "mobile-first, emerging market" is: mid-range Android, 4G with frequent drops, metered data, 375px wide, English plus a local language.

## Performance budgets (set them, then check them)
| Metric | Good target |
|---|---|
| Largest Contentful Paint | under 2.5s on 4G mid-range phone (aim under 2s) |
| Interaction to Next Paint | under 200ms |
| Cumulative Layout Shift | under 0.1 |
| JavaScript shipped on first view | under about 170KB compressed for content pages; keep apps lean and split by route |
| Total first-view weight | under about 500KB where data is costly; hero image under about 100KB |
| Requests on first view | as few as practical; inline critical CSS |

How to hit them:
- Ship less JavaScript: server-render or statically generate content, split by route, lazy-load below-fold and heavy widgets (charts, maps, editors), avoid large UI or animation libraries for small needs, audit dependencies.
- Images: AVIF or WebP, `srcset` and `sizes`, explicit width and height or `aspect-ratio`, `loading="lazy"` below the fold, compress aggressively, avoid autoplay video; prefer a poster and tap to play.
- Fonts: system fonts or at most two subsetted WOFF2 files, `font-display: swap`, preload the main one; avoid icon fonts, use inline SVG sprites.
- CSS: prefer utility or scoped CSS that is purged; avoid huge unused frameworks.
- Third parties: each analytics, chat or tag script is a tax. Load after interaction or idle, or drop.
- Cache aggressively with hashed filenames; use a service worker for repeat visits if appropriate.

## Low bandwidth and data cost
- Show text and structure first, media later. Never block meaningful content on images.
- Offer a "data saver" (lower-res images, no autoplay, no prefetch) honouring `Save-Data` and `navigator.connection` where available.
- Make heavy actions explicit: show file sizes before download or video play; allow resume for uploads; compress client-side before upload (images to about 1 to 2MP for ID or proof uploads where legible).
- Avoid polling loops and large payloads; paginate and send only needed fields.
- Do not auto-refresh or auto-play in ways that burn data.

## Offline and flaky networks
- Assume the connection drops mid-action. Design for it:
  - Preserve form input locally (draft) and restore after reload.
  - Queue actions (with a clear "Waiting to send" state) and retry with backoff; keep the user informed.
  - Make writes idempotent (client-generated request ID) so retries do not duplicate payments or records.
  - Show sync state in a stable place: Online, Offline, Syncing, Last synced 10:42, Failed with Retry.
- Cache the app shell and recently viewed data for read access offline; label stale data with its age.
- Distinguish "no connection" from "server error" from "timeout" in messages and in retry behaviour.
- Never lose a long form to a timeout or session expiry; extend sessions on activity and warn before expiry.
- For critical confirmations (payments), give a status lookup ("Check status") rather than inviting a risky retry.

## Low-end devices
- Limit DOM size and avoid layout thrash; virtualise long lists.
- Avoid heavy blur, large box-shadows, backdrop-filter, big gradients animating, and full-screen video backgrounds.
- Keep animations to transform and opacity; fewer simultaneous effects.
- Test with CPU throttling and on a real budget phone if possible.
- Memory: lazy-load images and components, free listeners, avoid keeping large JSON in state.
- Small screens: 320 to 360px wide is common; verify at 320px.

## Multilingual and localisation
- **Text expansion**: translations can be 30 to 40% longer than English (more for some languages); avoid fixed-width buttons and labels, test with long strings.
- **No text in images**; no concatenated sentence fragments (word order differs). Use full-sentence translation keys with placeholders and plural rules (ICU MessageFormat).
- **Formats via locale APIs** (`Intl.DateTimeFormat`, `Intl.NumberFormat`): dates, numbers, currency, phone numbers, names. Do not hard-code "$" or MM/DD/YYYY. Show currency codes or symbols local users expect (for example ZMW or K in Zambia, with clear formatting).
- **Names and addresses**: do not require first and last name or a postcode where not used; allow one full-name field; accept locally relevant ID formats; address as free text plus landmark or area where addresses are informal.
- **RTL support** if relevant: use logical CSS properties (`margin-inline-start`, `padding-inline`, `inset-inline`), mirror directional icons, test with `dir="rtl"`.
- **Language switcher**: visible, labelled in its own language ("Bemba", "Nyanja", "Français"), persistent, never a flag alone.
- **Fonts** must cover the scripts you support; diacritics must render correctly.
- Mixed-language UI: avoid half-translated screens; fall back gracefully and consistently.

## Plain language and low literacy
- Short sentences, everyday words, one idea each. Aim for roughly a grade 6 to 8 reading level for public services and finance.
- Put the key action and the key fact first. Avoid jargon, acronyms (spell out on first use), double negatives and legalese.
- Pair text with clear icons and examples ("Example: 0977 123 456"). Use numerals and units consistently.
- Instructions as numbered steps; one question per screen on mobile for complex forms.
- Offer help in context: a "What is this?" link, an example, a call or WhatsApp support option where that is how people actually get help.
- Large type and generous spacing; avoid tiny grey text.

## Trust for money, identity, and government
People hand over money and identity only when the interface feels competent and honest.
- **Clarity**: show amounts, fees, exchange rates, deadlines and consequences before confirmation. No surprises after the click.
- **Review step**: summary of what will happen (who, how much, from where, when) with a clearly labelled confirm button ("Pay K250 to ZESCO").
- **Receipts and references**: show a transaction reference, timestamp, and status immediately; offer to share or download; send a confirmation message.
- **Status and recovery**: explicit states (Pending, Successful, Failed, Reversed) with what to do next and how long it takes; support contact and reference number on every failure.
- **Security cues, honestly**: lock icons mean nothing; instead explain what you protect, show masked data (0977 ••• 456), show last login, notify on sensitive changes, session timeout with warning, and avoid asking for full credentials or PINs in unexpected places.
- **Consistency and identity**: official-looking, consistent branding; stable domain; avoid look-alike patterns that resemble phishing (urgent threats, odd redirects).
- **Data minimisation**: ask only what is needed, explain why for sensitive fields (NRC or national ID, phone, location), and comply with local data-protection rules.
- **Accessibility and inclusion** are trust signals and legal requirements for public services.
- **Error tone**: calm and specific; never blame the user; confirm whether money moved.

## Mobile money and local payments
- Offer the local rails users actually use (mobile money wallets, bank transfer, USSD, cards, cash agent) rather than card-only checkout.
- Flows are often **asynchronous**: the user approves a prompt on their phone. Show "Check your phone to approve the payment", a countdown or status polling, a manual "I've paid" check, and a safe timeout path; never charge twice on retry.
- Validate phone numbers leniently (accept +260, 0 prefix, spaces) and normalise; show detected network.
- Show amounts with currency, thousands separators and decimals as locally expected; avoid ambiguous formats.
- Provide offline-friendly alternatives (reference number to pay at an agent or branch).

## Shared devices and privacy
- Do not assume one person per phone: provide easy sign-out, avoid persistent logins on sensitive flows by default, do not show full balances or ID numbers without a tap to reveal.
- Allow "Remember me" only with clear scope; time out sessions on sensitive screens.
- Notifications and SMS content should not leak sensitive details on lock screens.
- Clear data on logout, including cached forms and drafts with personal data.

## Environments
- **Bright sunlight**: high contrast, avoid pale greys and thin type; consider a high-contrast mode; avoid colour-only status.
- **One hand and moving**: primary actions within thumb reach, big targets, avoid precision gestures and tiny close icons.
- **Noisy or silent settings**: never rely on sound alone; captions on video.
- **Interruptions**: save state continuously; resume where the user left off.
- **Low vision, older users, tired users**: bigger text, clear labels, fewer choices per screen, forgiving inputs.
