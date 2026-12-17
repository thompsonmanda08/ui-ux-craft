# Repository setup for discoverability

A checklist for maintainers. GitHub search and web search rank on the repository name, the About description, topics, and the README, in roughly that order.

## 1. Name
`ui-ux-craft` (keep "ui" and "ux" in the name; they are the highest-volume search terms).

## 2. About description (paste into the repo's About box, 350 characters max)
```
Open-source UI/UX design skill for Claude Code, Cursor, Codex and other AI coding agents. Design, build, audit and polish interfaces with WCAG 2.2 accessibility checks, contrast-gated design tokens, stress tests and real-render verification. No AI slop.
```

## 3. Topics (GitHub allows 20)
```
claude-skills agent-skills claude-code claude skill-md ui-ux ui-design ux-design
design-system design-tokens accessibility wcag a11y frontend tailwindcss react nextjs
cursor ai-agents ai-coding
```

## 4. Settings
- Website field: link to the README or a docs page.
- Enable Issues and Discussions. Add labels: `good first issue`, `help wanted`, `rule-proposal`, `enhancement`.
- Upload a social preview image (1280x640) with the name and one-line pitch; it is what shows when the link is shared.
- Pin two or three `good first issue` tickets from the roadmap so new contributors have somewhere to start.

## 5. Releases
- Tag `v1.0.0` and attach `ui-ux-craft.skill` (a zip of `skills/ui-ux-craft` with the folder at the top level) so Claude app users can upload it.
- Write release notes in plain language; they are indexed too.

## 6. Listings (each is a backlink and a discovery channel)
- skills.sh (appears after people install with `npx skills add`)
- Community "awesome" lists for Claude skills, agent skills and Claude Code
- Agent skill directories and registries that accept submissions
- A short launch post: what problem it solves, a before and after screenshot, the install command

## 7. Keep it fresh
Search favours active repositories. Merge PRs promptly, keep the changelog current, and answer issues.

## 8. Commit hygiene
Commits in this repository carry only their human authors. Do not add AI co-author trailers. If your tooling adds one automatically, turn that off in its settings before committing.
