# Components and states

## State matrix
default, hover, focus-visible, active/pressed, selected, expanded, disabled, read-only, loading, success, error, empty. Define the ones that apply before building.

## Buttons
- primary (one per region), secondary, tertiary/ghost, destructive, link, icon-only (aria-label).
- Verb + object; same word through the flow: Publish, Publishing…, Published.
- Pending keeps width, shows spinner plus text, blocks repeat submit.
- Primary stays in the same place across similar screens. Destructive sits apart.
- Target ≥24px (WCAG 2.2 AA), aim 44px on touch.

## Forms
- Visible label above; hint below label; placeholder only as example.
- Correct type, inputmode, autocomplete. Never block paste. 16px+ on mobile.
- Validate on submit and on blur after editing; clear the error when fixed.
- Keep submit enabled so errors can be shown; focus first invalid field. Any other disabled control explains why in visible text.
- Error beside field: what is wrong and how to fix; aria-invalid + aria-describedby; icon or text, not color alone.
- Keep input after failure; warn before discarding unsaved work; map server errors to fields.
- Choose: radio (≤5, visible), select (many, known), combobox (searchable), switch (applies immediately), checkbox (applies on submit).
- File input: dropzone plus button, stated types and limits, per-file progress, cancel, retry, remove.

## Feedback
| Situation | Use |
|---|---|
| Field problem | inline error |
| Done, no decision | toast (errors persist; offer undo) |
| Page condition | banner |
| Must decide | alert dialog |
| Brief hint | tooltip (never essential) |
| Interactive context | popover |
| Focused subtask | dialog / bottom sheet |
| Side task | drawer |

## Dialogs
Header: title naming the action, close. Body scrolls. Footer: consistent cancel/confirm order. Focus in, trapped, returned; Escape closes; avoid nesting. Destructive: name object and consequence, button "Delete 3 files", focus the safe choice. Prefer undo when reversible. Status icon matches severity.

## Loading
Instant: nothing. Short unknown: spinner. Known layout: skeleton of the same size. Measurable: progress bar with step and cancel. Unmeasurable long task: honest indeterminate state, never a fake percentage. Background refresh keeps old content visible.

## Empty and error
What happened, why, next action. Separate: first use, filtered to nothing, permission denied, offline, failed, partial failure, 404. Offer retry.

## Tables and lists
- Semantic table; sortable headers announce direction; numbers right-aligned, tabular.
- Sticky header, row selection with bulk bar, column priority.
- Mobile: choose deliberately: hide low-priority columns, scroll with a visible cue, stacked rows, or detail view. Never clip.
- Large sets: server sort/filter/page; virtualize long lists.
- Pagination when users need position; "load more" for browsing; infinite scroll only if footer and back-position still work. State in URL.

## Composition
Prefer slots and compound parts (`Card.Header`) over many booleans. Extend native attributes, forward ref and className. Support controlled and uncontrolled where useful.

## Icons
One family, one stroke, fixed sizes, currentColor. No emoji as UI icons. Status icons pair with text.
