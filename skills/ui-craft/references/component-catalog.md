# Component catalog

## Rule
Never ship a browser-default control. Every control the user sees is a themed component from this order:
1. the project's existing component
2. its library (React + Tailwind: shadcn/ui; Vue: shadcn-vue; Svelte: shadcn-svelte; Angular: Material/CDK)
3. a copy-in collection (see `sources.md`), re-themed to tokens
4. your own, built on a headless primitive (Base UI, Radix, React Aria, Ark) or a styled native element

No library and plain HTML/CSS: style native elements fully (all states, both themes). Do not add a framework for this.
A native control is allowed only as a recorded decision (for example the OS picker on phones), and its closed state is still styled.
List every control the screens need in DESIGN.md with its source **before** writing page code. Build and theme it once in `components/ui`, then reuse.

## shadcn/ui names
`npx shadcn@latest view <name>` then `add <name>`: input, input-group, input-otp, field, label, textarea, select, combobox, native-select, checkbox, radio-group, switch, slider, toggle-group, calendar, button, button-group, spinner, badge, avatar, kbd, tooltip, popover, dropdown-menu, context-menu, hover-card, command, dialog, alert-dialog, sheet, drawer, sonner, toast, alert, progress, skeleton, empty, tabs, accordion, breadcrumb, pagination, sidebar, navigation-menu, table, card, item, separator, scroll-area, carousel, chart.
Adding is not designing: map colors, radius, height, type and motion to DESIGN.md.

## Required behaviour
| Need | Build it as | Must have |
|---|---|---|
| Text, email, search, URL, amount | input, or input-group | leading icon or unit **inside** the field, clear button for search, correct type/inputmode/autocomplete |
| Password | input-group with eye button **inside** the right edge | toggles type; `type="button"`, `aria-label`/`aria-pressed`; keeps focus and value; autocomplete current-password or new-password; rules shown for new password; caps lock hint; paste allowed. Never a separate "Show" button beside the field |
| One-time code | input-otp (one real input, segmented slots) | paste fills all, autocomplete="one-time-code", inputmode numeric, backspace, error state, resend with timer |
| Choose one, up to 5 | radio group, segmented toggle or choice cards | selected state beyond color |
| Choose one, many | select; combobox if long or searchable | themed popup, check mark, keyboard typeahead, groups, fits on screen |
| Choose several | checkbox group or multi-select combobox with removable chips | count, clear all |
| On/off now | switch | label, pending and failed state |
| Range | slider plus numeric value | keyboard steps, units |
| Number | input with stepper | min, max, step |
| Date, time | date picker (popover + calendar) | typed entry too, locale format |
| File | dropzone plus button | drag state, types and limits, file rows with progress, retry, remove |
| Color | swatches plus picker and hex field | contrast or preview |
| Long text | textarea | auto-grow, counter if limited |
| Toast | sonner or toast | icon by type, undo where reversible |
| Status label | badge: neutral, info, success, warning, danger | text, not color alone; not decoration |
| Confirm | alert-dialog | never `window.confirm`/`alert`/`prompt` |
| Hint on icon button | tooltip | plus accessible name |
| Actions list | dropdown-menu | keyboard, destructive item apart |
| Waiting | spinner, progress, skeleton | see `components.md` |
| Nothing there | empty | reason and next action |

## Every field
Label, hint, field, error as one unit (`field`). Same height (44px on touch), radius, border and focus ring across input, select, combobox, date and buttons in a row. States: default, hover, focus-visible, filled, invalid, disabled, read-only, loading; autofill styled for both themes.

## Before calling a screen done
Open each popup, type in each field, tab through, check dark theme and 360px. Anything that looks like an unstyled browser widget is a defect.
