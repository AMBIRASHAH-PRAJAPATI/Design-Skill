# Effects catalog

Select at most one signature effect and a few quiet details. Every entry needs: a purpose, a touch/keyboard equivalent or graceful absence, a reduced-motion form.

## Scroll and section transitions
| Effect | Build | Fits |
|---|---|---|
| Animated edges (bubbles, pixels, organic, diagonal) | SVG mask or clip-path at the boundary | playful pacing |
| Seamless blend (clouds, gradient, dissolve) | overlapping layers, opacity on scroll | narrative |
| Fullscreen takeover | pinned section, scale media from its box to viewport | one hero media moment |
| Expanding panel | clip-path inset() from small panel to 0 | introducing a chapter |
| Push-back | previous section scales ~0.95 and dims while next slides over (sticky) | stacked chapters |
| Typography zoom | scale a word/letter (SVG for sharpness) into the next background | bold brands, once |
| Shared elements | same element moves and resizes into next view (FLIP, Motion layoutId, View Transitions) | mockup to full UI |

## Cards
| Effect | Build |
|---|---|
| Background change | cross-fade a pseudo-element layer (color, pattern, glow) |
| Shape change | clip-path cut corners or notches; keep focus ring visible outside the clip |
| Micro interaction | small icon or element move, 150-250ms |
| Image reveal | clip-path circle() grows to cover; text contrast must hold |
| UI overlay | chart or checklist over blurred image; mock data labelled |
| Text reveal | detail appears on hover AND focus; visible by default on touch |
| Linked preview | hovering/focusing item swaps an image elsewhere (shared state) |
| Direction-aware hover | compare pointer entry position with element center to pick the slide side |
| Expand in place | the same card grows to show detail; restore focus and scroll |

## Cursor (desktop only)
Gate with `@media (hover:hover) and (pointer:fine)` and reduced motion. `pointer-events:none`, one rAF loop, transform only. Keep the native cursor unless the replacement is just as precise. Inertia: `pos += (target - pos) * 0.15`.

| Effect | How |
|---|---|
| Snap / magnetic button | within radius R, offset = (pointer - center) * 0.2-0.4 * (1 - d/R); spring back; hit area does not move away |
| Lag ring, inertia | lerp toward pointer |
| Dot trail, ghost copies, follow chain | each node lerps to the one before; ghosts lower opacity |
| Gooey follow, elastic blob | SVG goo filter on circles; stretch along velocity vector |
| Orbit dots, text ring | rotate children around pointer; text on SVG textPath |
| Pixel trail, sparkles, click burst | short-lived particles on canvas, capped count |
| Ink brush, word trail | canvas strokes or spaced words that fade |
| Repel dots, grid bulge, compass field | canvas grid; per point, displace or rotate by distance to pointer |
| Spotlight | radial-gradient mask at CSS vars --x --y; content still reachable without it |
| Invert circle | circle with mix-blend-mode: difference |
| View label | cursor shows View/Drag/Open over targets; target also has accessible name |
| Heading arrow | arrow appears or rotates on heading hover |
| Rubber band | SVG line or curve from element to pointer, spring release |
| Hover grow | scale ring over interactive targets |
| Hold to fill | progress while pressed; cancel on release; keyboard hold works; offer a non-hold alternative |
| Crosshair | two lines following pointer, for canvases and pickers |

## Text
| Effect | Note |
|---|---|
| Typewriter, text generate | full text available to screen readers at once; never delay instructions |
| Text hover (underline draw, color sweep, letter shift, split, distortion) | links keep a non-hover cue |
| Marquee, circular or looping text | pause control; duplicate copies aria-hidden |
| Mask reveal, staggered chars/words/lines | GSAP SplitText or CSS; cap total time |

## Motion details
Pulse to confirm (once, after success) · icon crossfade with slight blur · icon morph (menu/close, play/pause, plus/minus) · number roll (real values) · progressive blur · glow border · spring overshoot · staggered entrance · velocity-based skew or speed (clamp it) · rubber band past the edge / elastic overscroll · stage focus (dim, blur or scale down the rest while keeping it readable) · interruptible transitions · animated menus · tooltips, popovers, toasts · expandable cards and layout animation.

## Interface interaction patterns
All: interruptible, 150-300ms or a soft spring, reduced motion swaps movement for fade or instant.

| Pattern | Build | Use / guard |
|---|---|---|
| Drag lift | on pickup scale 1.02-1.05 and raise shadow; placeholder holds the slot; FLIP neighbours | reordering; keyboard or move buttons too |
| Avatar fan-out | stacked avatars spread with stagger on hover, focus or tap | real people only; names accessible; "+N" opens list |
| Toast stack | newest in front, older scaled and offset; expand on hover/focus | cap visible count; pause timers on hover/focus; errors persist |
| Swipe actions | row follows finger, actions revealed, threshold commits, else springs back; touch-action: pan-y | visible menu alternative; undo for destructive |
| Checkmark draw | SVG stroke-dashoffset after confirmed success | announce status in text |
| Carousel depth | side slides scaled, dimmed, offset by distance from center | buttons and keyboard; no forced autoplay |
| Delete collapse | fade, then collapse the row (grid-template-rows or FLIP), move focus to neighbour | offer undo; restore in place |
| Growing card | card expands into detail (layoutId or View Transitions) | focus moves in and returns; Escape closes |
| Shrinking headline | large title reduces into header as you scroll (scale, scroll-driven) | no layout jump; one h1 |
| Drawn underline | scaleX from the left, or SVG path draw | on hover and focus; current page stays marked |
| Gallery stretch | hovered or focused panel grows, siblings narrow | exception to transform-only: contain it and measure; stacked on mobile |
| Soft shake | 3 small decaying offsets (≤6px, ~300ms) on a rejected action | always with error text; never on every keystroke |

## Recipe: magnetic button
Use on a few hero-level actions, never dense toolbars or forms. Move only an inner layer so the hit area stays still. In radius R (about button width): offset = (pointer - center) * s * (1 - d/R), s = 0.2-0.4, clamp to 8px. Spring back on leave. Enable only for hover + fine pointer and no reduced motion. One rAF loop, cache the rect (refresh on scroll and resize), transform only. Check that clicking the edge still works.

Apply the same questions to any rich effect: when, how strong, does it hinder input, touch, reduced motion, cost.

## Creative visual engineering (WebGL, shaders, 3D)
Use only when the visual is part of the product's story.
| Effect | Approach |
|---|---|
| Image distortion, shader transition | textured plane, uniform progress 0-1, displacement map (OGL or three.js) |
| Liquid / fluid | noise displacement in fragment shader; SVG turbulence for small areas |
| Particles, interactive background | instanced or point geometry; pointer as uniform; capped count |
| 3D scene transitions | one camera timeline (GSAP) with scroll progress; preload assets |
| Physics / springs | tune stiffness (speed), damping (bounce), mass (weight); start with little bounce |
Keep timelines on one clock. Provide a static image for no-WebGL, reduced motion and low power; lazy-load; cap DPR at 2; pause off-screen; dispose textures and geometry; keep real text in the DOM.
