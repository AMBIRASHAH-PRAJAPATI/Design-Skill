# Design judgment

Checklists stop mistakes; these decisions make the page good.

## Start from content
List what the user must see and do, rank it, then lay out. Use real text and data. The subject's own vocabulary, objects and artifacts are the best source of a visual idea.

## Hierarchy
- One focal point per view. Rank with size, weight, position, space, then color.
- Squint test: blur the screenshot; the first thing you see must be the most important.
- Change at least two properties between levels (size and weight), not 1-2px.
- Secondary text is quieter, not unreadable.

## Color
1. Pick a neutral ramp first (tint it slightly toward the brand if wanted). It is most of the screen.
2. Choose one primary with a reason from brand or subject.
3. Add accent only if it has a separate job.
4. Define status colors apart from brand colors.
5. Build ramps in OKLCH for even lightness; check contrast per pair.
6. Rough balance: neutrals dominate, accent rare enough to mean something.
7. Dark theme is designed, not inverted: lighter surfaces for elevation, less saturated colors, no pure white on pure black.

## Type
- 1 family is often enough; 2 if they contrast in role (display vs text); add mono only for code or data.
- Check real strings, numerals, language coverage, weights.
- Type scale: ratio 1.2 for apps, 1.25-1.333 for marketing; fluid display sizes with clamp(). App example (rem): 0.75, 0.875, 1, 1.25, 1.5, 1.875, 2.25. Each step has a named role; no one-off sizes.
- Body 16px+, line height 1.4-1.6; headings 1.05-1.2; measure 45-80 characters.
- Tabular numerals in tables and counters.

## Space and layout
- **8-point grid:** spacing and sizing in 8, 16, 24, 32, 48, 64, 96; 4 as a half step for icons and dense controls. Line heights land on 4. Optical alignment may override.
- Give every element room to breathe: when unsure, add space between groups before adding borders. Dense tools stay compact on purpose.
- Space inside a group is clearly smaller than between groups.
- Align to few edges. Choose left alignment for reading; center only short content.
- Group with space first, then a divider, then a surface. Cards last.
- Vary section rhythm: not every section has the same height, structure and padding.
- Density matches use: tools used daily are denser than marketing pages.

## Finish details
- Nested radius: inner = outer - padding (min 4).
- Theme text selection, caret, scrollbar, focus ring, underline offset.
- More space above a heading than below it; balanced heading wraps.
- On coloured surfaces, tint secondary text from that hue instead of grey.
- One chart leads; accent only the series that matters.
- Illustration must show something true about the product.

## Load check
One primary task per view; group in small sets; about 4 options per decision before grouping or disclosure; never ask users to remember across screens.

## Signature
One memorable thing tied to the product: a type treatment, a live product demo, an unusual data view, a transition. Keep the rest calm.

## Critique loop
Screenshot, then ask: What is seen first? What could be removed? What looks like a template? Where does alignment break? Does mobile look designed or squeezed? Fix and repeat.

## Exploring a visual style
When the brief is open, look beyond current web trends: print, signage, editorial and product history, and the subject's own artifacts. Name what you borrow and why it fits.

## Critique scorecard
Rate each 0 (broken), 1 (acceptable), 2 (deliberate), with one line of evidence from a screenshot: hierarchy, composition, typography, spacing, colour, density, alignment, consistency, interaction clarity, responsiveness, accessibility, product fit, distinctiveness. Fix every 0 first. Distinctive does not mean unconventional.
