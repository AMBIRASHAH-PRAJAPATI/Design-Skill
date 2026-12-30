# Libraries

## Before adding one
Can the platform do it (dialog, popover, CSS, Intl)? Does the project already have it? Then check official docs: maintenance and last release, framework and SSR support, accessibility, bundle cost, license, exit cost. One library per job. State why in the report. This list is a shortlist, not an endorsement.

## Foundations by framework
| Stack | Headless | Styled / copy-own |
|---|---|---|
| React | Base UI, Radix, React Aria, Ark UI, Ariakit, Headless UI | shadcn/ui (Base UI default for new projects), Mantine, MUI, Chakra, Ant, Astryx (Meta; React 19+, StyleX, beta; has CLI and MCP) |
| Vue | Reka UI, Ark UI | shadcn-vue, PrimeVue, Vuetify |
| Svelte | Bits UI, Ark UI | shadcn-svelte |
| Angular | Angular CDK | Angular Material, PrimeNG |
| HTML | native dialog/popover/details | Web Awesome, DaisyUI (Tailwind classes) |

## By job
| Job | Options |
|---|---|
| Styling | Tailwind, CSS Modules, vanilla-extract, Panda, StyleX |
| Variants | cva, tailwind-variants |
| Positioning | CSS anchor positioning (check support), Floating UI |
| Forms / schema | React Hook Form, TanStack Form, VeeValidate, Conform / Zod, Valibot |
| Server data / state | TanStack Query, SWR / Zustand, Redux Toolkit, Pinia |
| Tables | TanStack Table + Virtual, AG Grid |
| Charts | Recharts, ECharts, visx, Chart.js, D3, Bklit UI |
| Toast, command, drawer | Sonner, cmdk, Vaul (check status) |
| Drag, carousel | dnd-kit, Embla |
| Editors, node graphs | Tiptap, Lexical, ProseMirror, React Flow |
| Icons | Lucide, Phosphor, Tabler, Heroicons, Iconoir, Iconify (keep one style) |
| Fonts | Fontsource, Google Fonts, Bunny Fonts, Fontshare |

## Animation and graphics
motion (replaces Motion One) · GSAP (all plugins free, including SplitText; proprietary license) · Anime.js · Lenis (optional) · AutoAnimate · Lottie/dotLottie · Rive · Theatre.js (check maintenance) · three.js, R3F, OGL · PixiJS, Konva, Two.js, Paper.js · Matter.js · Rough.js, Vivus · Typed.js · Swup (multi-page transitions; Barba.js has had little recent activity) · Tween.js, Shifty, OLA (value interpolation) · ShaderGradient · Remotion (video) · Manim (math video) · gifenc (GIF) · Sandpack (live code).

## Component and effect collections
magicui.design, reactbits.dev, animate-ui.com, ui.aceternity.com, kokonutui.com, 21st.dev, uiverse.io, motion-primitives.com, cult-ui.com, annnimate.com (GSAP; React, Vue, HTML; subscription beyond starter; MCP), osmo.supply (GSAP/Webflow; mostly paid), Vengeance UI (registry/domain spelled "vengenceui").
Unverified names: Forge UI, UI Lora, DesignB, Lume. Find the official source and license first; never guess a URL or API.

Review copied code: accessibility, reduced motion, extra dependencies, tokens. Agent tooling: `npx shadcn@latest mcp init`, `npx shadcn@latest view <item>` before `add`.
