# Verification

Use the project's existing tools first.

## Loop
build → capture → compare with DESIGN.md → test states and flows → fix → capture again.

## 1. Static
Type check, lint (eslint-plugin-jsx-a11y or equivalent), build, `slop_check.py`.

Optional second detector (third-party code, ask first): `npx impeccable detect src/` or against the dev server URL. Exit 2 means findings, 1 means it could not scan. Rendered rules (contrast, tiny text) need the URL.
Batch fixes between renders instead of re-shooting after every edit.

## 2. Browser
`visual_audit.py <url> --out audit` captures 360, 390, 768, 1024, 1440, 1920 in light and dark, plus reduced motion, and reports console errors, failed requests, overflow, missing alt, unnamed controls and small targets. `--axe path/to/axe.min.js` adds axe. Needs `pip install playwright && playwright install chromium`. **Open the images**; also check the project's own breakpoints and widths just around them.

## 3. Behaviour
- Main user flows end to end (Playwright tests if the project has or wants them)
- Every state: force loading, empty, error, offline, long and huge content
- Keyboard, Escape, focus return; touch without hover
- Slow network and CPU throttling
- A real phone for touch, keyboard overlap and performance (emulation is not enough)
- Chromium, Firefox and WebKit for new CSS or APIs

## 4. Regression
For repeated work: Playwright `toHaveScreenshot` or Storybook with visual testing; stories for component states.

## 5. Performance
Lighthouse on a production build. Report measured numbers only.

## Acceptance
- [ ] Matches approved direction and tokens
- [ ] Same action looks and behaves the same everywhere
- [ ] Primary job clear within seconds
- [ ] States built; no console errors or dead links
- [ ] Keyboard complete; contrast passes; reduced motion works
- [ ] No sideways scroll; mobile is designed, not squeezed
- [ ] No unmarked placeholders or unsupported claims

Say plainly what was not run.

## Viewport matrix
| Class | Widths |
|---|---|
| Small phone / phone | 320 (reflow), 360, 390 |
| Tablet | 768 (and landscape 1024×768) |
| Laptop | 1280, 1440 |
| Desktop | 1920 |

## Break it (worst-case data)
List every rendered value with its limit. Test: empty, one, very many, longest name and unbroken string, missing optional field, broken image, huge and negative numbers, plural forms, long translation, RTL if supported, 200% zoom, dark theme, inside its real container. Keep the fixtures behind a dev-only switch.

## Screenshot regression
Playwright `toHaveScreenshot`: per-pixel `threshold` defaults to 0.2 and allowed differing pixels to zero. Set `maxDiffPixels` or ratio only after observing noise in your own environment. Generate baselines in the same OS and browser as CI (a container), wait for fonts, disable animation, mask dynamic areas, review diffs before updating.

## Other layers
Component tests (states), interaction tests (keyboard, pointer), end-to-end for main flows, axe checks, Lighthouse on a production build.

## Final report
Use `assets/qa-report.template.md`.
