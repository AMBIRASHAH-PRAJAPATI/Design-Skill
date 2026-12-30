---
version: alpha
name: Example file converter (fictional)
description: A calm utility for converting files, built for repeat use on phones and laptops
colors:
  primary: "#1D4E5F"
  on-primary: "#FFFFFF"
  secondary: "#3E5964"
  neutral: "#F4F6F6"
  surface: "#FFFFFF"
  on-surface: "#14201F"
  danger: "#9B1C1C"
  on-danger: "#FFFFFF"
typography:
  h1: { fontFamily: Source Serif 4, fontSize: 2.25rem, fontWeight: 650, lineHeight: 1.15 }
  body: { fontFamily: Source Sans 3, fontSize: 1rem, fontWeight: 400, lineHeight: 1.55 }
  label: { fontFamily: Source Sans 3, fontSize: 0.9375rem, fontWeight: 600, lineHeight: 1.3 }
rounded: { sm: 4px, md: 8px }
spacing: { xs: 4px, sm: 8px, md: 16px, lg: 32px, xl: 56px }
components:
  button-primary: { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.label}", rounded: "{rounded.md}", height: 44px }
  button-primary-hover: { backgroundColor: "{colors.secondary}", textColor: "{colors.on-primary}" }
  button-destructive: { backgroundColor: "{colors.danger}", textColor: "{colors.on-danger}", height: 44px }
  dropzone: { backgroundColor: "{colors.surface}", textColor: "{colors.on-surface}", rounded: "{rounded.md}" }
  page: { backgroundColor: "{colors.neutral}", textColor: "{colors.on-surface}" }
---

## Overview
Job: convert a file in under a minute. The tool is the hero; no marketing block above it. Signature: each file is a "ticket" row that visibly changes from source format to target format. Motion: quiet.

## Colors
Neutrals carry the page. Deep teal is the only action color. Red only for destructive actions and errors, always with an icon and text.

## Typography
Serif headings for a document feel, sans for controls. Tabular numerals for sizes and progress.

## Layout
One column, 720px. Dropzone, then file list, then a sticky action bar on mobile.

## Elevation & Depth
Borders, not shadows. Shadow only on menus and dialogs.

## Shapes
4px inputs, 8px containers.

## Motion & Micro-interaction
150ms hover, 250ms row enter. Format label cross-fades on completion. Reduced motion: instant.

## Voice & Content Strategy
Name the file and the action: "Convert 3 files", "photo.heic is too large (limit: [real limit])". No speed or privacy claims unless verified.

## Components
File row states: queued, uploading (measured %), converting (indeterminate), done (download), failed (reason, retry), removed (undo toast).

## Do's and Don'ts
Do keep the download button where Convert was. Don't add testimonials, counters or decorative cards.

## Iconography
Lucide, 20px, currentColor.

## Accessibility
Dropzone also has a button. Progress and completion announced politely. 2px focus ring in primary.
