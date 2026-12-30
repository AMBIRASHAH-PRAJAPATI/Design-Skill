# Motion

## Gate
Purpose must be feedback, orientation, continuity, attention or storytelling. Frequent and keyboard actions get little or none.

## Choose the engine (lightest that works)
| Need | Use |
|---|---|
| Hover, press, fade | CSS |
| Scroll-linked, simple | CSS scroll-driven animations with @supports fallback |
| Route / shared element | View Transitions API, React ViewTransition |
| Component enter/exit, layout, gestures, springs | Motion |
| Timelines, pinning, text splitting, SVG morph | GSAP |
| Scalable line drawing, icon morph | SVG + CSS/GSAP |
| Designed vector playback | Lottie |
| Stateful interactive illustration | Rive |
| Many particles / 2D objects | Canvas, PixiJS |
| Physics bodies | Matter.js |
| 3D, shaders | three.js / R3F |
| Pre-rendered sequence | video (Remotion to make it) |

## Tokens (starting points)
instant 100ms; fast 150-200ms; base 200-300ms; slow 400-700ms (marketing only). Enter cubic-bezier(.22,1,.36,1); exit cubic-bezier(.4,0,1,1); exits shorter. Springs for drag and physical things. Stagger 30-60ms with a cap. Linear for progress.

## Page load and route rendering
- Render content first; animation enhances it. Never hide content until JS runs.
- No splash screen or fake preloader for ordinary pages.
- One orchestrated entrance at most; never delay the LCP element.
- Route change: keep shell stable, show pending state after ~150-300ms, skeleton matches layout, then move focus and announce the new title.
- Restore scroll on back.

## Choreography
Order by hierarchy; parent before children; one thing leads. One engine owns a given element. Animations are interruptible and reversible.

## Engineering
- transform and opacity; FLIP for layout changes; never `transition: all`.
- will-change only briefly and where measured.
- Scroll handlers: observers or library tools, not layout reads per event.
- Cap devicePixelRatio and particles; pause off-screen and on hidden tab.
- Lazy-load heavy engines; static fallback for WebGL failure.
- Clean up (useGSAP, gsap.context().revert(), cancelAnimationFrame, listeners).
- Test on a mid-range phone or CPU throttling.

## Reduced motion
Replace movement, parallax, zoom, loops and smooth scroll with fade or instant change. Keep state feedback.
