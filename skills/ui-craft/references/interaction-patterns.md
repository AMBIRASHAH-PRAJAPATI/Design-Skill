# Interaction patterns

Numbers are starting points; tune to project tokens. Foundations (visual hierarchy, 8-point grid, type scale) are design rules, not motion: see `design-judgment.md` and `typography-color.md`.

## Drag lift

- **What:** picked-up item rises above the list
- **User experiences:** item follows the pointer; a gap shows where it will land
- **Solves:** unclear what is being moved and where it goes
- **Use when:** reordering, kanban, moving between groups
- **Avoid when:** order is computed by the system, or 2 items (use move buttons)
- **States:** rest, hover handle, lifted, over target, dropped, cancelled, saving, save failed
- **Build:** scale 1.02-1.05, shadow up, placeholder keeps size, FLIP neighbours, roll back on failed save
- **Library:** dnd-kit (@dnd-kit/react is the newer API, still 0.x; @dnd-kit/core is the established one) or Pragmatic drag and drop
- **Keyboard:** Space lifts, arrows move, Space drops, Escape cancels
- **Touch:** drag from a handle so the page still scrolls; touch-action on the handle
- **Accessibility:** announce position changes in a live region; offer move up/down
- **Reduced motion:** no scale or FLIP travel; outline the lifted item
- **Performance:** transform only; measure once per drag
- **Mistakes:** whole row draggable on touch; no cancel; layout jump on drop

## Avatar fan-out

- **What:** overlapping avatars spread apart
- **User experiences:** collapsed group opens to show who is in it
- **Solves:** many people in little space
- **Use when:** collaborators, assignees, attendees
- **Avoid when:** names matter at a glance, or only one person
- **States:** collapsed, expanded, overflow +N, image missing
- **Build:** translateX per index with 30ms stagger; initials fallback
- **Library:** CSS
- **Keyboard:** each avatar or the group is focusable; Enter opens the list
- **Touch:** tap toggles; tap outside closes
- **Accessibility:** group has a text count; each name is exposed
- **Reduced motion:** instant expand or fade
- **Performance:** transform only; size images
- **Mistakes:** hover-only; neighbours shifting layout; invented people

## Toast stack

- **What:** newest toast in front, older ones tucked behind
- **User experiences:** messages arrive without covering the task
- **Solves:** several non-blocking results at once
- **Use when:** saved, copied, undo, background task done
- **Avoid when:** errors needing action in place, or legal text
- **States:** entering, visible, paused, expanded, leaving
- **Build:** cap 3 visible, offset and scale older ones, pause on hover, focus and hidden tab
- **Library:** Sonner, or Base UI/Radix toast
- **Keyboard:** reachable landmark and shortcut; Escape dismisses focused toast
- **Touch:** swipe along the entry axis; keep clear of safe area
- **Accessibility:** polite status; assertive only for urgent errors; persist errors
- **Reduced motion:** fade only
- **Performance:** transform and opacity; remove off-screen nodes
- **Mistakes:** auto-dismissing errors or undo too fast; toast for every keystroke

## Swipe actions

- **What:** row slides to reveal actions
- **User experiences:** thumb swipe archives or deletes
- **Solves:** slow access to frequent row actions on phones
- **Use when:** mail-like lists, queues
- **Avoid when:** horizontal scrolling content, desktop-first tables
- **States:** rest, dragging, revealed, past threshold, committed, undone
- **Build:** track 1:1, commit on distance (~40-50%) or flick velocity, rubber-band past limit, spring back on pointercancel
- **Library:** Motion drag, or Pointer Events
- **Keyboard:** same actions in a row menu or shortcut
- **Touch:** touch-action: pan-y; leave screen-edge system gestures alone
- **Accessibility:** gesture is never the only route; announce result
- **Reduced motion:** instant reveal and removal
- **Performance:** write transform directly; no state update per pointer move
- **Mistakes:** no undo on destructive; fights vertical scroll

## Checkmark draw

- **What:** a tick strokes itself in
- **User experiences:** clear sign the action succeeded
- **Solves:** uncertainty after submit
- **Use when:** rare or meaningful completions
- **Avoid when:** frequent saves (use a quiet text state)
- **States:** pending, success, failure
- **Build:** SVG path, stroke-dasharray to offset 0, 300ms, only after confirmed success
- **Library:** SVG + CSS
- **Keyboard:** none needed; do not steal focus
- **Touch:** same
- **Accessibility:** status text says what succeeded
- **Reduced motion:** show the completed tick
- **Performance:** cheap; run once
- **Mistakes:** drawing before the server confirms; replaying on every render

## Carousel depth

- **What:** side slides smaller and dimmer than the centre
- **User experiences:** a sense of position in a set
- **Solves:** flat rows give no focus
- **Use when:** small visual sets: products, covers
- **Avoid when:** comparison, essential content, long lists
- **States:** active, neighbour, far, first, last
- **Build:** scale and opacity from distance to centre; CSS scroll snap
- **Library:** Embla or CSS scroll-snap with scroll-driven animation
- **Keyboard:** arrows and buttons; focus stays on a visible slide
- **Touch:** native swipe with snap
- **Accessibility:** name the region, state '2 of 6', no forced autoplay; pause control if any
- **Reduced motion:** no scale or parallax
- **Performance:** transform/opacity; lazy-load far slides
- **Mistakes:** hidden slides still focusable; dots as the only control

## Delete collapse

- **What:** row fades and the list closes up
- **User experiences:** the list confirms what was removed
- **Solves:** items vanishing without a trace
- **Use when:** removing items from lists
- **Avoid when:** bulk deletes of hundreds, or large tables
- **States:** idle, removing, removed, undo, failed
- **Build:** fade, then grid-template-rows 1fr to 0fr or FLIP the siblings; restore on undo or failure
- **Library:** Motion layout/AnimatePresence, or CSS
- **Keyboard:** Delete key or button; focus moves to next item
- **Touch:** same button or swipe
- **Accessibility:** announce 'Removed X' with undo
- **Reduced motion:** remove immediately
- **Performance:** animate only the affected rows
- **Mistakes:** focus falls to body; no undo

## Growing card

- **What:** a card expands into its detail view
- **User experiences:** detail comes from where you clicked
- **Solves:** losing place between list and detail
- **Use when:** gallery or dashboard item to detail
- **Avoid when:** long forms or deep navigation that needs a URL page
- **States:** collapsed, opening, open, closing
- **Build:** View Transitions API or Motion layoutId; give it a URL; restore scroll
- **Library:** View Transitions, Motion
- **Keyboard:** Enter opens; focus moves in; Escape returns to the card
- **Touch:** full screen on small viewports; back gesture closes
- **Accessibility:** dialog or page semantics with a heading
- **Reduced motion:** cross-fade
- **Performance:** one shared element; avoid animating large blurred shadows
- **Mistakes:** text stretching during scale; back button leaves the site

## Shrinking headline

- **What:** large page title collapses into the header
- **User experiences:** more room while scrolling, context kept
- **Solves:** tall headers wasting space
- **Use when:** long articles, settings, list screens
- **Avoid when:** short pages; marketing heroes
- **States:** expanded, collapsing, compact
- **Build:** CSS scroll-driven animation on transform, or a sentinel with IntersectionObserver
- **Library:** CSS
- **Keyboard:** no change in tab order; focus not hidden under header
- **Touch:** same; respect safe-area top
- **Accessibility:** one h1; duplicate visual title is aria-hidden
- **Reduced motion:** switch at a threshold without scaling
- **Performance:** no layout reads on scroll; do not animate font-size
- **Mistakes:** content jumping as header height changes

## Drawn underline

- **What:** a line draws under a link or tab
- **User experiences:** feedback that text is interactive or current
- **Solves:** weak hover affordance
- **Use when:** navigation, inline emphasis
- **Avoid when:** long body text with many links (keep static underline)
- **States:** rest, hover, focus, current, visited
- **Build:** scaleX from left on a pseudo-element, or SVG path
- **Library:** CSS
- **Keyboard:** same effect on focus-visible
- **Touch:** current state shown without hover
- **Accessibility:** links distinguishable without color or motion
- **Reduced motion:** appears instantly
- **Performance:** transform only
- **Mistakes:** removing the underline that marks inline links

## Gallery stretch

- **What:** hovered panel widens, others narrow
- **User experiences:** preview more of one item
- **Solves:** many images, little width
- **Use when:** 3-6 image panels on wide screens
- **Avoid when:** text-heavy cards; small screens
- **States:** equal, expanded, focused
- **Build:** flex-grow or grid-template-columns transition with contain; this animates layout, so keep it small
- **Library:** CSS
- **Keyboard:** focus expands the same way; each panel a link
- **Touch:** stack vertically; no hover dependency
- **Accessibility:** text readable in every state
- **Reduced motion:** instant or no expansion
- **Performance:** measure frames; object-fit images; avoid on low-end
- **Mistakes:** text reflowing mid-animation; layout shifting the page

## Soft shake

- **What:** a short side-to-side nudge
- **User experiences:** the action was rejected
- **Solves:** silent failure
- **Use when:** wrong password, invalid submit
- **Avoid when:** ordinary typing, warnings, anything repeated often
- **States:** rest, rejected
- **Build:** 3 decaying offsets up to 6px, about 300ms
- **Library:** CSS keyframes or WAAPI
- **Keyboard:** focus the invalid field
- **Touch:** optional light haptic where supported
- **Accessibility:** error text linked with aria-describedby; motion is never the only signal
- **Reduced motion:** no movement; show the error
- **Performance:** transform only
- **Mistakes:** shaking a whole page; no message; retrigger not reset

## Other patterns worth using
- Optimistic update with rollback; undo window instead of confirm.
- Hold to confirm: slow while held, fast release, keyboard alternative.
- Bottom sheet with snap points (modal semantics, velocity dismiss).
- Command menu: no open animation for keyboard users who open it constantly.
- Scroll position restore and pending indicator on navigation.
