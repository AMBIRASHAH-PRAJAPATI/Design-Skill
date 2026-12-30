# Anti-slop

A tell is a default nobody chose. Keep one only with a reason written in DESIGN.md.

## Visual
- Purple/indigo/pink gradients, gradient headline text
- Pill badge above the hero and every section; tracked all-caps eyebrow labels
- Centered hero + two buttons + logo row + three identical icon cards + pricing + CTA
- Fake macOS window dots, fake dashboards, abstract blobs
- One radius and one soft shadow on everything; cards inside cards; accent bar on the card's left edge
- Fading grid background, glass blur and glow without purpose
- Generic icons or emoji as decoration
- Fade-up on every section, floating elements
- Unexamined pairs: Inter everywhere; cream + serif + terracotta; near-black + one acid accent
- 01/02/03 numbering on content that is not a sequence

## Copy
- Words to replace: elevate, unlock, seamless, supercharge, empower, leverage, revolutionize, effortless, world-class, next-generation, game-changer
- "Not just X, it's Y", triple fragments ("Fast. Simple. Powerful."), stacked em dashes
- "Get started" / "Learn more" where a specific verb fits
- Disclaimers under the CTA that nobody asked for
- Instead: name the user, the task and the concrete result, in the product's own words. Read the headline with a competitor's name in it; if it still works, rewrite.

## Data
- No "10,000+ users", "99.9% uptime", star ratings, quotes or logos without a source
- Mock data: realistic, varied (long names, zero, huge values), kept in `data/mock/`, labelled as sample, never shown as real

## Self-audit
List three things on the page that could appear on any product's page. Justify or replace each.

## The checker's limits
`slop_check.py` is a text heuristic. It cannot judge layout, hierarchy, whether a card or animation is needed, or whether a quote is real. A flagged gradient or phrase may be right: keep it with a reason (add `slop-ok` on the line). Zero findings proves nothing.

## More tells
- Eyebrow or kicker above headings (remove it)
- Accent bar down one side of a rounded box; nested cards
- Big-number hero metric template; sparklines, rings or icons filling stat cards
- Equal cards with equal charts; no chart clearly leads
- Coloured glows and shadows, hard offset shadows without a neobrutalist concept
- Emoji or unicode symbols as icons; monospace as a "technical" costume
- Pulsing or pinging things that are not live; every element a full pill
- Greeting headline ("Welcome back!"), a delta with nothing to compare to
- Arbitrary spacing values (`mt-[13px]`)
- Light or dark chosen by product category, not by where and how it is used

## Triage before changing
- **Heavy:** many tells across color, type, icons, copy: set a direction, then redo.
- **Light:** fix only what you found; keep palette, type, layout.
- **None:** say so; suggest small refinements and change nothing without agreement.

Fix in this order, each across the whole screen: spacing, color, icons, copy, type, layout, details, visuals, motion.

## After cleanup
A clean screen can still be a template: grey, Inter, one button, fits any product. Re-run the swap test. Quiet chrome, and richness in one or two places of real content (a chart, a rendered object, a live preview). Do not replace removed decoration with new decoration.
