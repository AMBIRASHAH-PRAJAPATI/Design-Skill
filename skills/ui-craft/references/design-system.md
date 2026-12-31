# Design system

## Token layers
primitive (`blue-600`) → semantic (`color-action`) → component (`button-bg`) → variant → UI.
Components use semantic or component tokens, never primitives. Add a component token only when it differs from semantic.

## Groups to define
- Color: background, surface, raised, overlay; text primary/secondary/muted/inverse; border subtle/default/strong; action; focus; success/warning/danger/info with foregrounds; chart series (distinct without relying on hue)
- Type: families, sizes (fluid where useful), weights, line heights, tracking
- Space, density modes (comfortable/compact) if the product needs them
- Size: control heights sm/md/lg, icon 16/20/24
- Radius, border width, shadow/elevation
- z-index: named scale (dropdown, sticky, overlay, modal, toast, tooltip)
- Breakpoints and container widths
- Motion: duration, easing, spring
- Interaction: hover, pressed, selected, disabled treatments

## Themes
Switch semantic values only. Respect system preference, allow override, avoid flash on load, set `color-scheme`. Support `forced-colors`.

## Naming and upkeep
`category-role-variant-state`. Name by purpose, not appearance. Each shared component documents purpose, props, variants, states, do/don't and an example. Deprecate with a replacement and migration note. Log breaking token changes in the DESIGN.md decision log.

## Component contract
Anatomy, variants, sizes, states, keyboard behaviour, responsive behaviour, content limits (long text, zero, huge).

## Also
Spacing tokens may scale by breakpoint. Align icons optically with text cap height. Version shared systems (semver) and keep a changelog.

## Design to code
- With Figma access: read variables, components and variants; map them to code tokens and components by name; list what has no match instead of guessing. Without access, ask for exports or screenshots and mark measurements as estimated.
- Design files rarely show loading, error, long text, focus or in-between widths: decide these and record them.
- Token pipeline: one source (DTCG-style JSON or CSS variables) transformed with Style Dictionary when more than one platform or theme needs it.
- Governance: owner, contribution rule (reuse, extend, then add), deprecation path, visual check on shared changes. Use `assets/component-contract.template.md`.
- When a design is costly or inaccessible to build, show the trade-off and propose the nearest workable version.
