# Audit Rubric

Use this to review an existing UI or to verify your own work. It gives you a repeatable score, a severity scale, and a report format, so critiques are specific and prioritised rather than vague.

## Procedure
1. **Context**: restate who, task, device and network (from the Frame step). Score against that context, not against an abstract ideal.
2. **Automated pass**: run `scripts/audit_html.py`, `scripts/contrast.py`, `scripts/screenshot.py` where possible. Record the findings.
3. **Look**: view screenshots at 375, 768 and 1280 wide. Squint test: is the primary action and hierarchy still visible when blurred?
4. **Walk the task**: perform the main job end to end, then the unhappy paths (error, empty, offline).
5. **Keyboard pass**: Tab through, operate overlays, check focus.
6. **Score** the eight dimensions below, list findings by severity, and propose fixes.
7. **Distinctiveness verdict** (not scored, always reported): could a competitor ship this screen unchanged by swapping the logo? If yes, name the parts that make it generic.

Run the audit in a fresh subagent when one is available, so the work is not grading itself. When it is not, the report's first line says "Self-review".

## Severity
| Level | Meaning | Examples | Action |
|---|---|---|---|
| **P0 Blocker** | Prevents task completion, loses data, or excludes users | Button not keyboard-operable; form loses input on error; text unreadable (contrast under 3:1); horizontal scroll hides primary action on phone | Fix before shipping |
| **P1 Major** | Significant friction or accessibility failure | Missing labels; no focus indicator; 4.5:1 contrast failures; no error messages; tiny targets; no empty state | Fix now |
| **P2 Minor** | Noticeable quality gap | Inconsistent spacing or radius; weak hierarchy; heading order; missing loading skeleton | Fix soon |
| **P3 Polish** | Refinement | Microcopy tone; subtle motion; icon alignment | Backlog |

## Scoring (100 points)
Score each dimension 0 to max. Use the criteria, not gut feel.

| Dimension | Max | Full marks mean |
|---|---|---|
| 1. Task clarity and flow | 15 | The job is obvious; one primary action per view; minimal steps; sensible defaults; clear progress and outcome |
| 2. Information hierarchy and layout | 15 | Clear reading order; grouping by proximity; consistent grid and spacing scale; works at 320 to 1440px; no layout shift |
| 3. Visual system consistency | 10 | Tokens used throughout; one type scale, radius and shadow family; limited palette; consistent components |
| 4. States and error handling | 15 | Empty, loading, error, offline, disabled, success all designed; errors actionable; input preserved; undo for destructive actions |
| 5. Accessibility | 20 | Keyboard operable, visible focus, labels, contrast, semantics, zoom and reflow, reduced motion, target size |
| 6. Content and microcopy | 10 | Specific verbs, plain language, helpful errors, realistic content, consistent terminology |
| 7. Performance and resilience | 10 | Meets budget for the audience; images and fonts optimised; handles slow or offline; no jank |
| 8. Interaction and motion | 5 | Immediate feedback; purposeful, short motion; touch and hover handled; no gesture-only paths |

Interpretation: **90+** ship-ready; **75 to 89** good, fix P1s; **60 to 74** needs a focused pass; **below 60** structural problems, redesign the weak areas first. Any open P0 caps the total at 59.

## Quick diagnostics per dimension
**Task clarity**: Can a new user say what to do in 5 seconds? Are there two competing primary buttons? Can steps or fields be removed or deferred?
**Hierarchy and layout**: Blur the screenshot; does the main element still stand out? Is spacing between groups larger than within groups? Any text lines longer than about 75 characters? Any fixed widths? Count the distinct left edges of text blocks: two or three reads as composed, more reads as scattered.
**Visual system**: Count distinct font sizes (target 6 or fewer), colours (one accent), radii (one or two), shadows (two or three). Any hard-coded values? Spacing off the 4px scale? Do nested radii follow outer minus padding? Do all shadows fall the same way? On dark, does each raised surface get lighter, and is `color-scheme` set?
**States**: Open the product with no data, slow network, and a forced error. Is anything blank, jumpy, or silent?
**Accessibility**: Can you finish the task with a keyboard? Is focus visible and not hidden? Do all inputs have labels? Pairs pass contrast? 200% zoom OK?
**Content**: Any "Submit", "OK", "Error", lorem ipsum? Are errors specific? Is terminology consistent?
**Performance**: Weight and LCP on throttled 4G; images sized? Fonts subset? JS lazy-loaded?
**Interaction**: Does every tap respond within 100ms? Is anything hover-only? Any gesture without a button?

## Report template
```
# UI/UX audit: <product or screen>
Context: <who, task, device, network>
Score: <NN>/100  (Task 12/15 · Layout 11/15 · System 7/10 · States 8/15 · A11y 12/20 · Content 7/10 · Perf 7/10 · Interaction 3/5)
Distinctiveness: <specific to this brief, or what makes it generic>

## What works
- <2 or 3 specific strengths worth keeping>

## Findings (ranked)
### P0
1. <Where>: <what is wrong>. Impact: <who is affected and how>. Fix: <specific change, with code or token if useful>.
### P1
...
### P2 / P3
...

## Verification
- Ran: <scripts and manual checks>. Not run: <what and why>.

## Recommended next steps
1. <highest leverage fix first>
```

## Rules for good critique
- Be specific: point to the element and the evidence (a measurement, a screenshot, a line of code).
- Explain the user impact, not just the rule.
- Provide the fix, preferably as a diff or token change.
- Rank by impact times frequency; do not bury a P0 under twenty nits.
- Praise what works, so it survives the redesign.
- Distinguish facts (contrast is 2.8:1) from opinions (I would make the heading bolder).
