# Performance and layout stability

Targets (75th percentile, field): LCP ≤2.5s, INP ≤200ms, CLS ≤0.1. Lab tools approximate; say which you measured.

## Fix layout shift
1. Map routes and flows. 2. Record with throttling, narrow and wide. 3. Interact: submit errors, label swaps, live counters, dialogs, lazy lists, late banners, font swap. 4. Group by cause. 5. Fix by reserving space; do not hide or delay content. 6. Re-record to prove it.
Causes: images or embeds without dimensions, late-inserted banners, font metrics, buttons resizing between labels, proportional digits, scrollbar appearing (`scrollbar-gutter: stable`), animating layout properties.

## Loading
LCP element in initial HTML, not lazy, preloaded if discovered late. Split by route; dynamic-import heavy widgets; analyse the bundle. Self-host and subset fonts.

## Rendering
Choose static, server, client or streaming per route. Keep client boundaries small; server and first client render must match.

## React (check official docs and `vercel-react-best-practices` for detail)
Priority: remove request waterfalls; cut bundle weight (direct imports, lazy heavy code); server-side work; dedupe client fetches; then re-renders. Derive during render instead of syncing with effects; keep state low; memoize after measuring. `npx react-doctor@latest --no-telemetry` for an audit (third-party, ask first).

## Runtime
Break long tasks, virtualise long lists, debounce or use transitions for typing, workers for heavy processing.
