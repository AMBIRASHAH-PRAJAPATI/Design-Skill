#!/usr/bin/env python3
"""Heuristic scan for slop and UI mistakes. Findings are prompts to review.
Add `slop-ok` on a line to accept it."""
import re, sys, pathlib

EXT = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".astro", ".html", ".css", ".scss", ".json", ".mdx"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", "coverage", "out", "vendor"}
TOKEN_FILES = re.compile(r"(tokens?|theme|globals|tailwind\.config)", re.I)
WORDS = r"\b(elevate|unlock|seamless(ly)?|supercharge|empower|revolutioni[sz]e|effortless(ly)?|world-class|next-gen(eration)?|game.?changer|delve|cutting-edge|hassle-free|look no further|in today's (digital|fast-paced) world)\b"
RULES = [
    ("gradient", r"\b(from|via|to)-(purple|violet|indigo|fuchsia|pink)-\d+|linear-gradient\([^;]*\b(purple|violet|indigo)\b", "stock purple gradient"),
    ("gradient-text", r"bg-clip-text|background-clip:\s*text", "gradient headline text"),
    ("fake-proof", r"\b\d[\d,.]*[kKmM]?\+\s*(happy\s+)?(users|customers|teams|developers|downloads)|trusted by|99\.9+%", "claim needs a source"),
    ("placeholder", r"lorem ipsum|\bJohn Doe\b|\bJane Doe\b|\bAcme (Inc|Corp)\b", "placeholder content"),
    ("transition-all", r"\btransition-all\b|transition:\s*all\b", "list properties"),
    ("pulse", r"\banimate-(pulse|ping|bounce)\b", "looping motion: is it live or loading?"),
    ("eyebrow", r"\buppercase\b[^\"'`]*\btracking-(wide|wider|widest)\b|\btracking-(wide|wider|widest)\b[^\"'`]*\buppercase\b", "tracked uppercase label"),
    ("side-bar", r"\bborder-l-[248]\b|border-left:\s*[2-9]px\s+solid", "one-sided accent bar"),
    ("off-grid", r"\b-?(m|p|gap|space)[trblxy]?-\[(\d*[13579])px\]", "off-scale spacing"),
    ("glow", r"shadow-\[0_0_\d+px", "coloured or zero-offset glow"),
]
# Visible copy: text between tags, or a quoted string containing a space.
COPY = re.compile(r">([^<>{}]+)<|\"([^\"\n]*\s[^\"\n]*)\"|'([^'\n]*\s[^'\n]*)'|`([^`\n]*\s[^`\n]*)`")
HEX = re.compile(r"(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![\w-])")
LINKISH = re.compile(r"(href|to|id)\s*[=:]\s*\{?[\"'`]#[\w-]*[\"'`]\}?|url\(#[\w-]+\)")

def tags(text, names):
    """Yield (line, name, full opening tag), tolerating newlines and JSX braces."""
    for m in re.finditer(r"<(%s)(?=[\s/>])" % names, text):
        depth, quote, i = 0, "", m.end()
        while i < len(text):
            c = text[i]
            if quote:
                quote = "" if c == quote else quote
            elif c in "\"'`":
                quote = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif c == ">" and depth <= 0:
                break
            i += 1
        yield text.count("\n", 0, m.start()) + 1, m.group(1), text[m.start():i + 1]

def scan(path, text):
    lines = text.splitlines()
    out = []
    def add(n, key, why, hit=""):
        if not (0 < n <= len(lines) and "slop-ok" in lines[n - 1]):
            out.append((n, key, why, hit[:60]))
    markup = path.suffix in {".tsx", ".jsx", ".vue", ".svelte", ".astro", ".html"}
    if markup:
        for n, line in enumerate(lines, 1):
            for m in re.finditer(r">([^<>{}]+)<", line):
                if re.search("[\U0001F300-\U0001FAFF\u2728\u2705\u26A1]", m.group(1)):
                    add(n, "emoji", "emoji in interface; use the icon set", m.group(1).strip())
    for n, line in enumerate(lines, 1):
        for key, pat, why in RULES:
            m = re.search(pat, line, re.I)
            if m:
                add(n, key, why, m.group(0))
        if not line.lstrip().startswith(("import ", "//", "*", "/*")):
            pieces = [next(g for g in m.groups() if g is not None) for m in COPY.finditer(line)]
            if markup and line.strip() and not re.search(r"[<>{}=;()]", line):
                pieces.append(line)  # bare text line inside an element
            for p in pieces:
                w = re.search(WORDS, p, re.I)
                if w:
                    add(n, "copy", "filler marketing word", w.group(0)); break
        if re.search(r"\boutline-none\b|outline:\s*(none|0)\b", line) and not re.search(r"focus(-visible)?:(ring|outline|border|shadow)", line):
            add(n, "focus", "confirm a visible focus style replaces the outline")
        if not TOKEN_FILES.search(path.name) and path.suffix != ".json" and not re.match(r"\s*--[\w-]+\s*:", line):
            m = HEX.search(re.sub(r"--[\w-]+\s*:\s*#[0-9a-fA-F]+", "", LINKISH.sub("", line)))
            if m:
                add(n, "hex", "raw color; use a token", m.group(0))
    primitive = {"ui", "primitives"} & {x.lower() for x in path.parts[:-1]}
    if path.suffix in {".tsx", ".jsx", ".vue", ".svelte"} and not primitive:
        for n, name, tag in tags(text, "select|input"):
            if name == "select" or re.search(r"\btype=[\"'](file|checkbox|radio|range|date|time|color)[\"']", tag):
                add(n, "native-control", "browser-default control; use the themed component", tag.replace("\n", " "))
    if markup:
        for n, name, tag in tags(text, "input|Input"):
            if re.search(r"\stype=[\"']password[\"']", tag):
                add(n, "password-toggle", "fixed password type; add an eye toggle inside the field", tag.replace("\n", " "))
        for n, line in enumerate(lines, 1):
            if re.search(r"(?<![\w.])(window\.)?(alert|confirm|prompt)\(\s*[\"'`]", line):
                add(n, "browser-dialog", "use a dialog or toast", line.strip())
        for n, name, tag in tags(text, "img|Image"):
            if not re.search(r"\balt\b|\{\.\.\.", tag):
                add(n, "img-alt", "image without alt", tag.replace("\n", " "))
        for n, name, tag in tags(text, "div|span"):
            if re.search(r"\bonClick=|@click=|\bon:click=|\bonclick=", tag) and not re.search(r"\brole=", tag):
                add(n, "div-click", "use a button or link", tag.replace("\n", " "))
    if path.suffix in {".css", ".scss"} and re.search(r"@keyframes|\banimation:", text) and "prefers-reduced-motion" not in text:
        out.append((1, "motion", "check reduced-motion handling (may live in a global file)", ""))
    return out

def main(root="."):
    root = pathlib.Path(root)
    if not root.exists():
        print(f"path not found: {root}"); return 2
    files = [root] if root.is_file() else [p for p in root.rglob("*") if p.is_file() and p.suffix in EXT and not SKIP & set(p.relative_to(root).parts) and not p.name.endswith(("lock.json", ".min.js", ".min.css"))]
    total = 0
    for f in files:
        for n, key, why, hit in scan(f, f.read_text(errors="ignore")):
            print(f"{f}:{n} [{key}] {why}: {hit}"); total += 1
    print(f"\n{total} finding(s) in {len(files)} file(s). Zero findings does not mean good design.")
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
