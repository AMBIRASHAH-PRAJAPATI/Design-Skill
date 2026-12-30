# Companion skills (optional)

Third-party skills and CLIs can run scripts, add hooks, use the network and change files. **Do not install or run without the user's approval.** Read SKILL.md, scripts and hooks first. Prefer project install over global. Commands change; check each README.

| Tool | Install | Call it for | Know first |
|---|---|---|---|
| unslop (Damir Sokolovsky, CC BY 4.0) | `npx skills add heydamir/unslop` or `claude plugin install unslop --marketplace heydamir/unslop` | de-slopping an existing screen, RTL and CJK checks | bundled snapshot/video scripts need Playwright; image generation may cost money |
| impeccable (Paul Bakaus, Apache 2.0) | `npx impeccable install` | critique, audit, polish commands; detector (`npx impeccable detect`) | offers an edit hook; optional telemetry and online direction catalog |
| taste-copywriting (Leonxlnx, MIT) | `npx skills add Leonxlnx/taste-skill --skill taste-copywriting` | copy pass | keep `--skill`: the repo also holds a design skill with a Stop hook that runs commands |
| Hallmark (Together AI, MIT) | `npx skills add nutlope/hallmark` | second-opinion audit, studying a reference | overlaps this skill |
| Hairline (Lucas Markes, MIT) | `npx skills add lucasmarkes/hairline` | pointer-reactive isometric line illustrations (`/hairline-create`, `/hairline-adopt`) | illustration only; skills.sh reported a security warning on one of the two |

## Order for a slop check
`slop_check.py`, then `visual_audit.py` and your own look, then one outside reviewer (impeccable detect or unslop). Stacking all of them adds noise.

## Illustrations
Use Hairline when a line figure can explain a real concept of the product (queue, limit, pipeline). Offer 2-3 concepts, match stroke color to tokens, provide a text equivalent and a still state for touch and reduced motion. Icons stay from the icon set.

## Conflicts
User, then the project's DESIGN.md, then this skill, then the companion. Known differences: unslop uses a 4px scale and avoids bouncy springs (ours: 8-point rhythm with 4px steps, springs only for physical interactions); impeccable allows animating blur and shadow when smooth (ours: measure first); the taste design skill asks for many landing sections (ours: only what the content needs).
