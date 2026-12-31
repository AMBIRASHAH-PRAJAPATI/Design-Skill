---
version: alpha
name: REPLACE
description: REPLACE one sentence about product and feel
# GRAYSCALE PLACEHOLDERS. Replace every color, size and font with a decision for this product.
colors:
  primary: "#222222"
  on-primary: "#FFFFFF"
  secondary: "#555555"
  tertiary: "#333333"
  neutral: "#F5F5F5"
  surface: "#FFFFFF"
  on-surface: "#111111"
  danger: "#8B0000"
  on-danger: "#FFFFFF"
typography:
  h1: { fontFamily: REPLACE, fontSize: 2.5rem, fontWeight: 700, lineHeight: 1.1 }
  h2: { fontFamily: REPLACE, fontSize: 1.75rem, fontWeight: 650, lineHeight: 1.2 }
  body: { fontFamily: REPLACE, fontSize: 1rem, fontWeight: 400, lineHeight: 1.6 }
  label: { fontFamily: REPLACE, fontSize: 0.875rem, fontWeight: 550, lineHeight: 1.3 }
rounded: { sm: 4px, md: 8px, lg: 16px }
spacing: { xs: 4px, sm: 8px, md: 16px, lg: 32px, xl: 64px }
components:
  button-primary: { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.label}", rounded: "{rounded.md}", height: 44px }
  button-primary-hover: { backgroundColor: "{colors.secondary}", textColor: "{colors.on-primary}" }
  button-destructive: { backgroundColor: "{colors.danger}", textColor: "{colors.on-danger}", rounded: "{rounded.md}", height: 44px }
  input: { backgroundColor: "{colors.surface}", textColor: "{colors.on-surface}", rounded: "{rounded.sm}", height: 44px }
  page: { backgroundColor: "{colors.neutral}", textColor: "{colors.on-surface}" }
  link-accent: { backgroundColor: "{colors.surface}", textColor: "{colors.tertiary}" }
---

## Overview
Product, audience, primary job. Concept in one sentence. Signature element. Motion level. References used and what was adapted.

| Reference | URL | Inspected (live / partial / no) | Adapted | Why | Changed to stay original |
|---|---|---|---|---|---|
| | | | | | |

Searches run:
Libraries and tools considered (name, URL, chosen or rejected, why):

Directions considered and why one was chosen:

## Colors
Role of each color. Status colors (success, warning, info). Dark theme values, or why none.

## Typography
Families, why, fallbacks, language coverage. Scale including h3, caption, code. Number style.

## Layout
Grid, max width, breakpoints, spacing rhythm, alignment, density. ASCII wireframe per key page.

| Area | Desktop | Tablet | Mobile |
|---|---|---|---|
| Navigation | | | |
| Hero / header | | | |
| Grid and cards | | | |
| Forms | | | |
| Tables | | | |
| Dialogs / drawers | | | |
| Footer | | | |

## Elevation & Depth
Levels and when each is used. z-index scale.

## Shapes
Radius and border rules.

## Motion & Micro-interaction
Duration and easing tokens, what animates, what never does, reduced-motion behaviour.

## Voice & Content Strategy
Tone, terms to use and avoid, button and error patterns, sources for every number and quote.

## Components
**Control inventory (complete before building).** Delete rows the product does not need.

| Control | Source (existing / library name / custom) | Variants | Notes |
|---|---|---|---|
| Input, input group | | | |
| Password with eye toggle | | | |
| OTP | | | |
| Select, combobox | | | |
| Checkbox, radio, switch, slider | | | |
| Date picker | | | |
| File dropzone | | | |
| Button | | | |
| Toast | | | |
| Badge | | | |
| Dialog, alert dialog, drawer | | | |
| Tooltip, popover, menu | | | |

For each: variants, sizes, all states, behaviour, copy rule.
Buttons, links, inputs and validation, select, checkbox/radio/switch, cards, tables, tooltip, popover, toast, banner, dialog and alert dialog (header, body, footer), drawer, navbar, sidebar, footer, tabs, pagination, skeleton, spinner, progress, empty, error, badges.

| Component | Source (existing / library / new) | Variants | States | Keyboard | Mobile |
|---|---|---|---|---|---|
| Button | | | | | |
| Input | | | | | |
| Dialog | | | | | |

Data: tables, sorting, filtering, pagination, charts.
Architecture: tokens file, config and JSON, utils and hooks, state ownership, validation library.

## Do's and Don'ts
Specific to this product.

## Iconography
Library, stroke, sizes, color rules, status and alert icons.

## Accessibility
Targets, focus style, keyboard notes.

## Performance
Budgets, image and font strategy, lazy loading, heavy dependencies.

## Acceptance Criteria
- [ ] Viewports inspected: 360, 390, 768, 1024, 1440, 1920
- [ ] All states and main flows tested
- [ ] Keyboard, contrast, reduced motion checked
- [ ] No console errors, overflow or unsupported claims

## Assumptions and Open Questions

## Decision Log
Date, decision, reason.
