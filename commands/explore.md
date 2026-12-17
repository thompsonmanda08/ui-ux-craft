---
description: Explore two or three structurally different design directions with trade-offs and a recommendation, before building
argument-hint: "<brief or screen> [--build]"
---

Use the ui-ux-craft skill in **Explore** mode.

Brief: $ARGUMENTS
If the brief is empty, ask what screen or product to explore and who it is for.

1. Frame the problem in a few lines: who the user is, their main task, the context (device, connection, frequency of use), and the one action that matters most. State your assumptions so they can be corrected.
2. Read `DESIGN.md` and the existing tokens and components if they exist. Directions must fit inside them unless the brief asks for a new look.
3. Produce two or three directions that differ in **structure** (layout, flow, information density, navigation), not only in colour or font. For each:
   - a one-sentence design thesis;
   - a working prototype in the project's stack, or one HTML file each if there is no stack, using realistic content, not lorem ipsum;
   - what it is good at, what it costs, and who it suits.
4. Check each against the anti-slop list in `SKILL.md`, and run `audit_html.py` on each prototype so no direction wins by hiding a P0 or P1.
5. Recommend one direction and say why, in two or three sentences.
6. Stop there unless `--build` was given. With `--build`, build the recommended direction with every state (empty, loading, error, success) and run the verify loop from `SKILL.md`.
