# Design-Skill (`ui-craft`)

A frontend design-and-engineering agent skill for building, redesigning, restyling, animating, and reviewing web interfaces in any framework.

## Install

```sh
npx skills add AMBIRASHAH-PRAJAPATI/Design-Skill -g
```

Or copy [`skills/ui-craft`](skills/ui-craft) manually into your agent's global skills folder:

- **Google Antigravity / Codex:** `~/.gemini/config/skills/ui-craft` (or `~/.agents/skills/ui-craft`)
- **Claude Code:** `~/.claude/skills/ui-craft`

## What's inside

- [`skills/ui-craft/SKILL.md`](skills/ui-craft/SKILL.md) — workflow: inspect → research → direction → `DESIGN.md` → build → verify
- [`skills/ui-craft/references/`](skills/ui-craft/references) — design systems, components, patterns, effects, motion, accessibility, copy, architecture, anti-slop, QA, and companion skills
- [`skills/ui-craft/assets/`](skills/ui-craft/assets) — `DESIGN.template.md`, `DESIGN.example.md`, and `design-research.template.md`
- [`skills/ui-craft/scripts/`](skills/ui-craft/scripts) — `slop_check.py`, `visual_audit.py` (optional Playwright), and `test_slop_check.py`
- [`skills/ui-craft/NOTICE.md`](skills/ui-craft/NOTICE.md) — credits and upstream attributions

## Checks

```sh
python3 skills/ui-craft/scripts/test_slop_check.py
python3 skills/ui-craft/scripts/slop_check.py <src>
python3 skills/ui-craft/scripts/visual_audit.py <url>   # requires Python playwright
```
