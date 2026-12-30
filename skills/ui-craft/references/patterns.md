# Pattern library

Pick by user need; state why. Format: pattern — use when / watch out.

## Layout
- Single column — reading, forms / too wide lines
- Split screen — two equal ideas, sign-up with proof / order on mobile
- Split pane — list and detail tools / collapse on small screens
- Editorial grid — content-led brands / needs real imagery
- Asymmetric or bento grid — items of unequal weight / not for equal items
- Masonry — varied image heights / breaks reading order
- Dense dashboard — expert daily use / rank metrics, do not tile everything
- Sticky storytelling — explaining a process / static fallback
- Horizontal rail — browsing peers / show it scrolls, keyboard reachable
- Full-bleed, overlap, diagonal edge — pacing / contrast and clipping
- Variable-width cards — mixed content sizes / keep reading order
- Timeline — sequence only
- Infinite canvas — spatial work / needs zoom controls and non-pointer access

## Navigation
Top bar (few destinations); sidebar (many, app); bottom bar (3-5 mobile); mega menu (large catalogs); command palette (power users, never the only route); breadcrumbs (hierarchy); tabs (peer views); stepper (ordered task); collapsing or floating header (must not cover content or focus); contextual action menu; nested navigation (two levels, show where you are).

## Content
Progressive disclosure, accordion, comparison table, before/after slider (keyboard operable), filter and sort, interactive product preview, data story, expandable detail, layered disclosure (summary, detail, raw).

## Interaction
Inline edit, multi-select, drag to reorder (provide buttons too), swipe and long-press (always a visible alternative), undo/redo, optimistic update (roll back and explain on failure), keyboard shortcuts (discoverable, not hijacking the browser), presence cursors, direct manipulation (resize, move on canvas; with numeric inputs as the alternative).

## Flows
- **Onboarding:** reach first value fast; skippable; teach in empty states.
- **Sign-in:** few fields, password manager and paste friendly, passkey or social where real, no account enumeration.
- **Settings:** grouped; say whether changes save automatically or on button; danger zone apart.
- **Upload and process:** choose, validate, options, per-file progress, result preview, download, retry, say where files are processed and how long kept (only if true).
- **Multi-step:** show steps, allow back without loss, review before commit.
- **Checkout or pricing:** total and terms visible before paying.
- **Search:** debounce, keep query in URL, helpful zero results.

## UX laws to check against
- **Fitts:** important targets large and near.
- **Hick:** fewer, grouped choices; disclose progressively.
- **Doherty:** acknowledge within 400ms; show progress for longer work.
- **Jakob:** follow familiar conventions.
- **Proximity and chunking:** group related items in small sets.
- **Von Restorff:** make the one key thing differ.
- **Peak-end:** finish flows well.
- Also: visible system status, recognition over recall, preserve scroll position, user can undo or cancel.
