#!/usr/bin/env python3
"""Check this skill's own integrity: file references, required patterns, sources and skills."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
text = {p: p.read_text(errors="ignore") for p in root.rglob("*") if p.suffix in {".md", ".html"}}
names = {p.name for p in root.rglob("*") if p.is_file()}
errors = []
external = {"SKILL.md", "DESIGN.md", "design-research.md"}
for p, t in text.items():
    for ref in re.findall(r"`((?:references/|assets/|scripts/|examples/)?[\w.-]+\.(?:md|py|html))`", t):
        if pathlib.Path(ref).name not in names | external:
            errors.append(f"{p.name}: missing {ref}")
for p in (root / "references").glob("*.md"):
    if p.name not in "".join(t for q, t in text.items() if q != p):
        errors.append(f"orphan reference: {p.name}")
everything = "".join(text.values()).lower()
need = ["drag lift", "avatar fan-out", "toast stack", "swipe actions", "checkmark draw", "carousel depth",
        "delete collapse", "growing card", "shrinking headline", "drawn underline", "gallery stretch", "soft shake",
        "visual hierarchy", "input-otp", "eye button", "browser-default", "faqs", "8-point", "type scale", "astryx", "details.so", "osmo", "annnimate", "maxibestof",
        "mobbin", "typewolf", "fontsinuse", "carbondesignsystem", "polaris", "gov.uk", "designsystem.digital",
        "ui-research", "design-system-patterns", "frontend-design", "ui-ux-pro-max", "design-taste-frontend",
        "emil-design-eng", "apple-design", "web-design-guidelines", "unslop", "impeccable", "hallmark",
        "taste-copywriting", "hairline", "grill-me", "break-ui", "improve-animations", "animation-vocabulary",
        "gestures", "gsap-skills", "lottie", "scroll-world", "threejs-animation", "icon-design", "svg logo designer",
        "oklch-skill", "untangle-codebase", "codebase-design", "fix-layout-shift", "react-doctor",
        "vercel-react-best-practices", "stageshow", "ffmpeg-skill", "hyperframes", "remotion"]
errors += [f"missing topic: {n}" for n in need if n not in everything]
skill = (root / "SKILL.md").read_text()
desc = re.search(r"^description: (.*)$", skill, re.M)
if not desc or len(desc[1]) > 1024: errors.append("description missing or over 1024 characters")
if len(skill.splitlines()) > 150: errors.append("SKILL.md over 150 lines")
print("\n".join(errors) or f"ok: {len(text)} documents, {len(need)} required topics")
sys.exit(1 if errors else 0)
