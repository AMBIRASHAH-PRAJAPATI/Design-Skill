# Architecture and engineering

Follow the framework's idioms and the existing structure. New React/TS example:
```
src/ app/ components/{ui,…} features/<x>/ config/ content/ data/mock/ hooks/ lib/ styles/ types/
```
Vue, Svelte and Angular: same separation (primitives, features, config, utils) using composables, stores or services.

## State ownership
server (query cache) · URL (filters, page, tab) · form (form library) · global (theme, session) · local (everything else). Do not copy server data into global stores.

## Data
Model loading, error, empty, stale and mutating. Cancel stale requests, debounce search, validate external data at the boundary, roll back failed optimistic updates.

## Config and rendering
Repeated content renders from typed config or JSON with stable ids. `as const satisfies`. Status maps in a Record or variants. TS for logic and types; JSON for editable content, validated. Do not turn a static section into a schema.

## Components and utils
One job, typed props, composition over flags, extract at real reuse. Pure utils; formatting with Intl. No `any`, unsafe casts or silenced errors without a reason.

## Performance
LCP ≤2.5s, INP ≤200ms, CLS ≤0.1. Server/static render where possible; split routes; lazy heavy code; sized AVIF/WebP with srcset; priority only for the LCP image; subset fonts; virtualize long lists; no fetch waterfalls; measure before memoizing.

## Security (front end)
No secrets in client code. Avoid raw HTML injection; sanitize if unavoidable. Validate on the server too. rel="noopener" on new-window links, restrictive CSP, check uploaded file type and size on both sides. Do not keep sensitive tokens in localStorage. Audit new dependencies.

## SEO (public pages)
Server-rendered content, unique title and description, one h1, canonical, Open Graph image, sitemap, robots, real links, structured data only for true facts.

## Multi-language and RTL
Externalize strings, allow ~40% text growth, logical CSS properties, mirror directional icons, Intl for dates, numbers, plurals, fonts that cover the scripts.

## Privacy
Ask consent where law requires, with accept and reject equally easy; no dark patterns.

## Module design and refactoring
- Prefer deep modules: a small interface hiding real behaviour. Deletion test: if removing a module removes complexity, it was a pass-through.
- Add a seam only when something actually varies across it.
- Untangling: map imports, check git for files that change together, pick the highest-leverage area, pin behaviour with tests or screenshots, move in small commits, delete dead code and special cases, keep a decision log.
