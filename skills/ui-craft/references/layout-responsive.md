# Layout and responsive design

- Content first: design the narrowest meaningful layout, then add columns when content allows. Put breakpoints where the layout breaks, not at device names.
- Intrinsic before breakpoints: `repeat(auto-fit, minmax(min(16rem,100%),1fr))`, `flex-wrap`, `min()`, `clamp()`.
- Grid for two-dimensional structure and alignment across items; flex for one-dimensional runs.
- Container queries for reusable components; media queries for page shell and user preferences.
- Fluid space: `clamp()` on section padding; keep component spacing on the scale.
- Images: `srcset`/`sizes`, `<picture>` for art direction, width and height or `aspect-ratio`.
- Viewport: `viewport-fit=cover` with `env(safe-area-inset-*)`; `dvh`/`svh` instead of `vh` for full-height; do not disable zoom; keep actions visible with the on-screen keyboard.
- Tablet is its own case: two panes or wider gutters, touch targets still large.
- Navigation: choose the pattern per width (see `patterns.md`); never only shrink the desktop bar.
- Flex overflow: `min-width: 0` on the shrinking text child, `flex-shrink: 0` on icons, avatars and actions, `overflow-wrap: anywhere` for long strings.

## Platform support (checked Dec 2026; re-check before relying on it)
| Feature | Note |
|---|---|
| Container queries, `:has()`, popover | usable in current major browsers |
| Same-document view transitions | Baseline since Oct 2025 |
| CSS anchor positioning | core Baseline since Jan 2026; keep a fallback for edge cases |
| Scroll-driven animations | Baseline since Oct 2026 (Firefox 159); older browsers need a static fallback |
| Cross-document view transitions | added in Firefox 162, Dec 2026; progressive enhancement |
| Scroll-triggered CSS animations | not in all browsers; use IntersectionObserver |
