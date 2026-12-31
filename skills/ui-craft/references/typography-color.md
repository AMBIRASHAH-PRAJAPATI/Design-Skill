# Typography and colour

## Type
- Define roles (display, h1-h3, body, small, label, caption, data), each with size, weight, line height, tracking.
- Fluid sizes: `clamp(min, rem + vw, max)`; keep a rem term so zoom still works.
- Pairing: contrast in one dimension (serif/sans, or width), similar x-height. One family is fine.
- Variable fonts: one file for several weights; use `font-optical-sizing: auto` when an opsz axis exists.
- Loading: self-host, WOFF2, subset by script, preload only the critical face, `font-display: swap` or `optional`, and a fallback with `size-adjust`/`ascent-override` to limit shift.
- Measure 45-80 characters. `text-wrap: balance` for headings, `pretty` for prose.
- Multilingual: confirm glyph coverage; tall scripts (Devanagari, Thai, Vietnamese) need more line height; do not letter-space connected scripts.
- Research: typewolf.com, fontsinuse.com, fontshare.com. Check each font's licence.

## OKLCH
`oklch(L C H / a)`: L 0-1 perceived lightness, C 0 to about 0.4 colourfulness, H degrees.
- Build ramps by stepping L with stable H; reduce C near both ends.
- High chroma can leave the sRGB gamut: check, reduce C, and give P3 extras behind `@media (color-gamut: p3)`.
- Equal L does not guarantee contrast: measure every pair (`scripts/contrast.py`, or an OKLCH-aware tool).
- `color-mix(in oklch, …)` for hover and tints.

## Contrast
Text 4.5:1; large text (24px, or 18.66px bold) 3:1; control boundaries, icons that carry meaning and focus indicators 3:1. APCA is useful extra information, not the WCAG 2.2 test.

## Themes
Semantic tokens only (`surface`, `text-muted`, `action`…). Light, dark and, where needed, `prefers-contrast` and `forced-colors`. Set `color-scheme`. Dark mode: lighter surfaces for elevation, lower chroma, re-check every pair. Apply the saved theme before first paint.
