---
name: ui-craft
description: Design-and-engineering workflow for front-end work in any framework. Inspect the project, research real references, make design decisions in DESIGN.md, build accessible reusable components with purposeful motion, then verify in a real browser and audit for AI slop. Use whenever building, redesigning, restyling, animating or reviewing a website, landing page, dashboard, web app, component, form, table, navbar, modal or UI copy, even if the user only says "make a page" or "make it look better".
---

# UI Craft

Design first, code second. Web front end only: not backend, databases, server auth, infrastructure, native apps or games (consuming their APIs is in scope). Produce an interface that belongs to this product, behaves predictably and is verified.

`SKILL_DIR` below means the folder containing this file. Run scripts with that full path from the project directory.

## Priority when rules conflict
1. The user's explicit request
2. The existing project (DESIGN.md, tokens, components, stack)
3. Accessibility and usability
4. Consistency
5. Visual novelty and motion

## Size the job
| Size | Examples | Do |
|---|---|---|
| Fix | bug, copy, one component | 1 (light), 5, 6. Follow what exists. |
| Feature | new page or flow | 1, 2 (focused), 4 (extend), 5, 6 |
| New / redesign | new product or look | all steps |

## Name the surface
**Persuade** (landing, pricing): distinct and bold. **Operate** (apps, tools, dashboards): scannable and familiar. **Read** (docs, articles): comprehension first. **Experience** (portfolio, showcase): the work leads, chrome recedes.
Refining keeps identity, behaviour, copy and everything out of scope. Redesigning keeps content and function and replaces the look; do not half-polish the old one.

## 1. Inspect and understand
Classify the task and, for open briefs, ask in rounds: `references/discovery.md`.
Read the code before proposing anything: framework and version, rendering model, routing, package manager, component library, styling and tokens, fonts, icons, form/data/state tools, tests, lint. Run the app and look at it if you can. Note what to reuse and what is inconsistent.
Establish product, audience, the primary job of each screen, real content and data, brand, constraints. Ask only what blocks you (max 3 questions); record other assumptions.

## 2. Research
Start from `references/sources.md`, then **search the web** beyond it for this task: comparable products, patterns, techniques, visual styles, libraries and tools. The lists here are a starting set, not a limit, and go out of date. Open the pages; for UI, look at them or screenshot them. Without web or browser access, say so and ask for links or screenshots. DESIGN.md must list the URLs actually opened.

Method: `references/research.md`. Log in `design-research.md` (template in `assets/`). Never claim to have seen a page you did not open.

## 3. Direction
`references/design-judgment.md`. For an open brief, propose 2 directions that differ in layout and type, each with concept, palette, type pair, ASCII wireframe, signature element, motion level. If the user or brand already fixes the direction, propose 1. Swap test: if it would suit an unrelated product unchanged, revise.

## 4. Decide: DESIGN.md
Start from `assets/DESIGN.template.md` (worked example: `assets/DESIGN.example.md`; do not reuse its values). Use the project's existing design doc if it has one. Lint: `npx @google/design.md lint DESIGN.md`; if unavailable, check contrast manually and report it.
Before showing it, check DESIGN.md itself against `references/anti-slop.md` and for self-contradictions.
For new work or redesigns, **get user approval before building**, unless told to proceed unattended.

## 5. Build
Order: tokens, primitives, composed components, layouts, pages, states, motion. Use only DESIGN.md tokens; update it first if something new is needed. Reuse before creating.

Read only what the task needs:
| Task involves | Read |
|---|---|
| tokens, themes, design-to-code | `references/design-system.md` |
| fonts, colour, OKLCH, dark mode | `references/typography-color.md` |
| layout, responsive, browser support | `references/layout-responsive.md` |
| **any control or field (always read)** | `references/component-catalog.md` |
| buttons, forms, dialogs, tables | `references/components.md` |
| page structure, navigation, app flows | `references/patterns.md` |
| any animation, gesture or transition | `references/motion.md` |
| drag, swipe, toast, delete, card and similar patterns | `references/interaction-patterns.md` |
| cursor, scroll, text, WebGL effects | `references/effects.md` |
| icons, SVG, logos, illustration | `references/icons-illustration.md` |
| charts and data | `references/dataviz.md` |
| UI text | `references/copy.md` |
| **any site text the user has not supplied** (always read) | `references/content-writing.md` |
| files, state, refactoring, security, SEO, i18n | `references/architecture.md` |
| CLS, speed, React performance | `references/performance.md` |
| interactive UI | `references/accessibility.md` |
| dependencies | `references/libraries.md`, then `references/libraries-verified.md` |
| video, audio, Lottie | `references/multimedia.md` |
| hand-drawn style (only if the brief fits) | `references/handdrawn.md` |
| other design skills | `references/specialist-skills.md` |

## 6. Verify
Scale checks to the job: a fix needs the affected view and states. Follow `references/qa.md`:
1. `python SKILL_DIR/scripts/slop_check.py <src>`
2. `python SKILL_DIR/scripts/visual_audit.py <url>` and **look at the screenshots**
3. Exercise flows and states; check keyboard and reduced motion
4. `references/anti-slop.md`
5. Break it with worst-case data; check colour pairs with `python SKILL_DIR/scripts/contrast.py`
6. Fix, re-run, repeat until acceptance checks pass

Use `assets/qa-report.template.md`. Report: what changed, references used, libraries added and why, checks run with results, what was **not** verified, placeholders to replace. A clean script run is not proof of good design.

## Always
- **No browser-default controls.** Use themed library or project components: password with an eye button inside the field, segmented OTP input, themed select, dropzone, toasts, badges. List them with their source in DESIGN.md before building.
- No invented testimonials, logos, statistics, ratings, claims or progress. Use real data or a marked placeholder.
- Every control has hover, focus-visible, active, disabled and (if async) pending states. Every data view has loading, empty, error and success.
- Keyboard and touch work; reduced motion is honoured.
- One signature effect per page.
- Study references; do not copy their design, text or assets. Check licenses of copied code.
- Examples: `examples/walkthrough.md`, `examples/patterns-demo.html`. Templates: `assets/brief.template.md`, `assets/component-contract.template.md`, `assets/motion-spec.template.md`.
