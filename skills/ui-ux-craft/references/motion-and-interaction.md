# Motion and Interaction

Motion earns its place by doing one of four jobs: **feedback** (this registered), **orientation** (where did that come from or go), **continuity** (this is the same object changing), or **attention** (look here, rarely). Anything else is decoration and costs performance, battery and patience.

## Decide in this order
1. **Should this animate at all?** If the user triggers it dozens of times a day (typing, list navigation, command palette, tab switching), the answer is usually no.
2. **What job does it do?** Feedback, orientation, continuity or attention. No job, no animation.
3. **Which properties?** `transform` and `opacity` only, unless there is no alternative.
4. **Which curve?** Ease-out for things entering or responding to the user.
5. **How long?** The shortest duration that still reads; see the table.
Deciding in this order prevents the common failure of choosing a fancy effect first and justifying it afterwards.

## Timing
| Job | Duration | Notes |
|---|---|---|
| Hover, press, toggle, checkbox | 80 to 150ms | Feels immediate |
| Small element in or out (tooltip, menu, toast) | 150 to 220ms | Exit slightly faster than entrance |
| Panels, modals, drawers, page-section transitions | 200 to 320ms | Larger distance, longer time |
| Large or choreographed transitions | up to 500ms | Rare; never block interaction |
| Anything the user waits through | Under 400ms total | Longer feels slow |

Frequent actions (typing, navigating lists, toggling filters) get the shortest or no animation; people repeat them hundreds of times.

## Easing
- **Entering** and **user-initiated**: ease-out (fast start, gentle stop), for example `cubic-bezier(.2,.8,.2,1)`.
- **Exiting**: ease-in, or ease-out with a shorter duration.
- **Moving between two on-screen positions**: ease-in-out.
- Linear only for progress bars, spinners and continuous loops.
- Springs suit direct manipulation (drag, sheets) and playful brands; keep them damped.

## Performance rules
- Animate `transform` and `opacity` only. Animating `width`, `height`, `top`, `left`, `margin`, or `box-shadow` triggers layout or paint and janks on low-end phones. For height reveals, use `grid-template-rows: 0fr to 1fr` or measured max-height sparingly.
- Use `will-change` only briefly on elements about to animate; remove afterwards.
- Avoid animating large blurred or filtered areas (`backdrop-filter`, big `filter: blur()`), especially on mobile.
- Keep to one or two simultaneous animated elements near the focus of attention.
- Prefer CSS transitions and the Web Animations API over JS-driven frame loops; use `requestAnimationFrame` if you must.
- Test on a throttled CPU (DevTools 4x slowdown) and a real mid-range phone when the audience uses them.

## Reduced motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
}
```
Better than blanket removal: replace large movement with a short fade, keep state feedback (colour change), and stop autoplaying loops.

## Feedback and responsiveness
- Acknowledge every input within about 100ms: pressed state, spinner on the button, optimistic update.
- Show where the result landed: highlight the newly added row briefly, scroll it into view, move focus when appropriate.
- Prevent accidental double actions: disable or debounce while pending, and make operations idempotent server-side.
- Skeletons, not spinners, for content areas; stable dimensions so nothing jumps.
- Do not animate layout shifts caused by late-loading content; reserve space.

## Hover, touch, and pointer differences
- Hover does not exist on touch. Never hide essential controls or information behind hover; provide a tap or visible alternative. Use `@media (hover: hover)` to scope hover-only enhancements.
- Active (pressed) state on touch must be immediate; remove the 300ms tap delay (`touch-action: manipulation`).
- Use `pointer: coarse` queries to enlarge targets and spacing on touch devices.
- Long-press and double-tap are hidden gestures: use them only as shortcuts, never as the only path.

## Gestures
- Swipe (dismiss, reveal actions), pull-to-refresh, pinch-zoom: follow platform conventions, provide visible button equivalents, and make them cancelable mid-gesture.
- Do not hijack browser back-swipe, native scroll or zoom. Avoid scroll-jacking, parallax that moves content out of reading position, or horizontal scroll inside vertical scroll without a clear affordance.
- Drag and drop: show a drag handle, show valid drop targets, and provide keyboard and menu alternatives ("Move up / Move to").

## Microinteractions worth the effort
- Button press and loading states; success checkmark that settles.
- Toggle and checkbox transitions.
- Inline validation appearing smoothly (no height jump).
- Reorder and delete: items slide to close the gap so the user keeps their place.
- Copy to clipboard: icon changes to a check plus "Copied" for 1.5s.
- Progress and completion: a determinate bar for known work, a calm completion state at the end (peak-end).

## Page and route transitions
- Prefer instant navigation with a fast skeleton to long wipes. If you animate, keep shared elements consistent (View Transitions API is a good progressive enhancement) and never delay the next page.
- Keep scroll position on back; reset to top (and move focus) on forward navigation.
- Preserve state when switching tabs or filters.

## Checklist
- Does each animation have a job? Delete the ones that do not.
- Under 300ms for most UI, with ease-out for entrances?
- Only transform and opacity animated?
- Reduced-motion handled?
- Works with no hover, and with keyboard?
- Smooth on a throttled CPU?
