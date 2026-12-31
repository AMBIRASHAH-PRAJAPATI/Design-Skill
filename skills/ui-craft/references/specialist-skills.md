# Specialist skills

Read from their repositories on 31 Dec 2026 (mostly the main SKILL.md, not every reference file or script). Ideas marked integrated are restated in this skill's words; no files are copied.

## Rules
- Companions run third-party instructions and sometimes scripts, hooks, network calls or paid services. Ask the user before installing or running; read SKILL.md and scripts first; project scope over global.
- One design director per task. User, then DESIGN.md, then this skill, then the companion.
- Known differences: unslop prefers a 4px scale and no bouncy springs; taste's landing rules favour many sections; here only content earns a section.

| Skill | Source (github.com/…) | Licence | Taken | Where | Activate for | Mode |
|---|---|---|---|---|---|---|
| ui-research | emilkowalski/skills | MIT | evidence labels, 4-6 references, one recommendation | research.md | unsolved interaction or new surface | integrated |
| design-system-patterns | wshobson/agents | MIT | token layers, theming, pipeline | design-system.md | multi-theme or shared system | integrated |
| frontend-design | anthropics/skills | see its folder | independently stated: commit to a direction, avoid defaults | design-judgment.md | new visual work | companion |
| ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | MIT | priority order: access, touch, performance, style | qa.md, critique | searchable style/palette data | companion |
| design-taste-frontend | Leonxlnx/taste-skill | MIT | anti-default stance | anti-slop.md | landing pages | companion |
| emil-design-eng | emilkowalski/skills | MIT | frequency gate, cheapest tool, origin, scale rule | motion.md | building motion | integrated |
| apple-design | emilkowalski/skills | MIT | pointer-down response, interruptibility, springs | motion.md | gesture-rich UI | integrated |
| web-design-guidelines | vercel-labs/agent-skills | no repo licence found; link only | points to Vercel guidelines | qa.md, sources.md | code review | companion |
| unslop | heydamir/unslop | CC BY 4.0 | extra tells, triage | anti-slop.md | cleanup | integrated + companion |
| impeccable | pbakaus/impeccable | Apache 2.0 | surface modes, finish details, load check | SKILL.md, design-judgment.md | audit/polish | integrated + companion |
| hallmark | nutlope/hallmark | MIT | none copied | - | second-opinion design | companion |
| taste-copywriting | Leonxlnx/taste-skill | MIT | copy principles | copy.md | writing UI text | integrated |
| hairline | lucasmarkes/hairline | MIT | when to illustrate | icons-illustration.md | line figures | companion |
| grill-me | mattpocock/skills | MIT | question rounds with recommendations | discovery.md | open briefs | integrated |
| break-ui | emilkowalski/skills | MIT | worst-case data | qa.md | any data-driven component | integrated |
| improve-animations | emilkowalski/skills | MIT | review modes | motion.md | motion audit | integrated |
| animation-vocabulary | emilkowalski/skills | MIT | name effects | motion.md | vague requests | integrated |
| gestures | emilkowalski/skills | MIT | track/release, velocity | motion.md | drag, swipe, sheets | integrated |
| gsap-skills | greensock/gsap-skills | MIT | not duplicated: API detail | libraries.md | writing GSAP | companion |
| lottie | diffusionstudio/lottie (text-to-lottie); LottieFiles/motion-design-skill | check / MIT | motion purpose and player note | multimedia.md | authoring Lottie | companion |
| scroll-world | oso95/scroll-world | MIT | static fallback, budget gate | multimedia.md | paid AI flythrough | companion |
| threejs-animation | cloudai-x/threejs-skills | MIT | not duplicated: mixer API | effects.md | 3D animation | companion |
| icon-design | Jaksenc/icon-design | MIT | reuse-match-draw order | icons-illustration.md | icon work | integrated + companion |
| SVG Logo Designer | rknall/claude-skills | no licence found; link only | own checklist only | icons-illustration.md | logo request | companion |
| oklch-skill | jakubkrehel/oklch-skill | MIT | gamut, contrast caution | typography-color.md | palettes | integrated + companion |
| untangle-codebase | ArtemkaDev/caldo-skills-codex (adaptation); Mrsavage92/codebase-untangler | MIT | safe refactor steps | architecture.md | tangled code | integrated |
| codebase-design | mattpocock/skills | MIT | deep modules, deletion test | architecture.md | module design | integrated |
| fix-layout-shift | emilkowalski/skills | MIT | record, fix, prove | performance.md | CLS | integrated |
| react-doctor | millionco/react-doctor | modified MIT | run the CLI | performance.md | React audit | companion |
| vercel-react-best-practices | vercel-labs/agent-skills | no repo licence found; link only | priority order in own words | performance.md | React performance | companion |
| stageshow | original by Benji Taylor; read port rizaardiyanto1412/stageshow-js | MIT (port) | faux UI as labelled illustration | icons-illustration.md | marketing demos | companion |
| ffmpeg-skill | kajisho5/ffmpeg-skill | MIT | when to use | multimedia.md | video/audio files | companion |
| hyperframes | heygen-com/hyperframes | Apache 2.0 | when to use | multimedia.md | HTML video | companion |
| remotion | remotion-dev/skills | Remotion licence | when to use | multimedia.md | React video | companion |

## Install
Verified forms from the user or the project README:
```
npx skills add https://github.com/heydamir/unslop --skill unslop
npx impeccable install
npx skills add nutlope/hallmark -g
npx skills add Leonxlnx/taste-skill --skill design-taste-frontend
npx skills add Leonxlnx/taste-skill --skill taste-copywriting
npx skills add lucasmarkes/hairline
```
For the others follow the repository README; do not guess a command.
