# Accessibility (target WCAG 2.2 AA)

## Structure
Semantic elements first; ARIA only to fill gaps (follow APG patterns). One h1, ordered headings, landmarks, skip link, page titles, lang.

## Keyboard and focus
Everything operable; logical order; visible, unobscured focus. Composite widgets use arrow keys. Overlays trap and restore focus; only the top one responds to Escape. After route change or deletion, move focus somewhere sensible.

## Names and announcements
Every control has an accessible name matching its visible label. Live regions exist before updates; polite for status, assertive only for urgent errors. Do not announce animations or every typed character.

## Perception
Text 4.5:1, large 3:1, UI boundaries and focus 3:1. Never color alone, including charts. Works at 200% zoom, 320px reflow, increased text spacing, forced colors. Reduced motion honoured. Captions for video; no flashing over 3/s.

## Pointer and gestures
Targets ≥24px. Single-pointer and keyboard alternative to drag, swipe, multi-finger and hold.

## Cognition and recovery
Plain language, consistent placement, no surprise context changes, no unnecessary time limits. Sign-in allows paste and password managers. Errors are recoverable.

## Test
Automated (axe) finds only part. Also keyboard-only, and a screen reader (NVDA or VoiceOver) on main flows. If you cannot run one, say so.

## Levels and readability
Check each component, then the page, then the whole flow. For easier reading (including dyslexia): short paragraphs, left aligned, generous line spacing, no long all-caps or italics.
