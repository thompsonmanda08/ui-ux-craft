# Copy and Microcopy

Words are interface. Clear copy removes more friction than any visual change. Write for the person's goal, in their vocabulary, at the moment of need.

## Principles
1. **Clear before clever.** If a joke costs one second of confusion, cut it.
2. **Front-load the point.** Put the key word or action first ("Payment failed: card declined").
3. **Be specific.** Name the object, amount, time and consequence.
4. **Be brief.** Cut every word that does not change a decision. Short does not mean cryptic.
5. **Use the user's words.** Match the vocabulary from support tickets, interviews, and the domain, not internal terms.
6. **One voice.** Decide on a tone (calm, warm, direct) and apply it everywhere; adjust warmth by severity, with no jokes in errors or money moments.
7. **Active voice, present tense, second person.** "Choose a plan", not "A plan should be chosen".
8. **Sentence case** for UI text; avoid ALL CAPS and exclamation marks (reserve for rare delight).

## Buttons and links
- Use a verb plus object: "Create account", "Send payment", "Download receipt", "Add student".
- Never: "Submit", "OK", "Click here", "Yes/No" for consequential choices.
- Match the title of the dialog or page: heading "Delete project?" then buttons "Delete project" and "Keep project".
- Link text makes sense out of context ("View invoice 2041", not "Click here").
- Loading text uses the progressive form: "Saving…", "Sending…".

## Labels, hints and placeholders
- Label: a noun phrase ("Phone number"). Hint: a short constraint or example below ("Include country code, e.g. +260 97 1234567"). Placeholder: optional format example only; never a label.
- Explain why you ask for sensitive data next to the field ("We use this to verify your identity").
- Optional fields say "(optional)".

## Error messages
Formula: **What happened. Why (if known). What to do.**
- Bad: "Invalid input." / "Error 500." / "Something went wrong."
- Good: "That phone number looks too short. Enter 9 digits after the country code."
- Good: "We couldn't save your changes because you're offline. We'll retry when you're back online. Your edits are kept on this device."
- Do not blame ("You entered…"); describe the system's expectation instead.
- Do not show raw codes alone; add a reference ID for support in a quiet secondary line.
- Money: always state whether funds moved. "Payment not completed. You have not been charged."

## Empty states
- Lead with the benefit, then the action: "Track every payment in one place. Add your first payment."
- No results: "No students match 'mwan'. Check the spelling or clear filters." plus a button.

## Confirmations and success
- Say what changed and what happens next: "Invoice sent to chanda@example.com. They'll get a reminder in 3 days."
- Include a reference, a timestamp, and the next action for important events.
- Toasts are brief (under about 10 words) and include Undo when reversible.

## Destructive actions
- Title the consequence: "Delete 12 students?"; body states what is lost and whether it is reversible; buttons repeat the verbs.
- Never say "Are you sure?" alone.

## Onboarding and help
- Instruction first, explanation second. One idea per screen.
- Tooltips and hints: under about 12 words; do not hide essentials in them.
- Offer a next step in every dead end.

## Numbers, dates and units
- Format with the locale (`Intl`); include units and currency; avoid ambiguous dates (03/04) in multi-region products; use relative time ("2 hours ago") with an absolute time on hover or in a label for precision.
- Use "K250.00" or "ZMW 250.00" consistently, not both; align decimals in tables.

## Inclusive and global writing
- Avoid idioms, sports and cultural metaphors, and gendered defaults; use "they" for unknown persons.
- Describe people with abilities neutrally; avoid "crazy", "blind to", "dummy".
- Leave room for translation expansion, and keep sentences whole so they translate cleanly.

## Quick rewrite examples
| Before | After |
|---|---|
| "Submit" | "Send application" |
| "Invalid credentials" | "That email or password isn't right. Try again or reset your password." |
| "Are you sure you want to delete?" | "Delete invoice #2041? This can't be undone." with "Delete invoice" / "Keep" |
| "Oops! Something went wrong 😅" | "We couldn't load your courses. Check your connection and try again." |
| "No data" | "No payments yet. Payments appear here after your first transaction." |
| "Welcome to the future of learning" | "Learn at your own pace, on any phone." |
