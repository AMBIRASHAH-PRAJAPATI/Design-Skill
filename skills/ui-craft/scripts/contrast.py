#!/usr/bin/env python3
"""WCAG contrast. usage: contrast.py FG BG [FG BG ...]  (#rgb, #rrggbb or oklch(L C H))"""
import math, re, sys

def lin_rgb(c):
    c = c.strip().lower()
    m = re.fullmatch(r"oklch\(\s*([\d.]+)(%?)\s+([\d.]+)\s+([\d.]+)(?:deg)?\s*\)", c)
    if m:
        L = float(m[1]) / (100 if m[2] else 1); C = float(m[3]); h = math.radians(float(m[4]))
        a, b = C * math.cos(h), C * math.sin(h)
        l = (L + .3963377774*a + .2158037573*b) ** 3
        s_m = (L - .1055613458*a - .0638541728*b) ** 3
        s = (L - .0894841775*a - 1.2914855480*b) ** 3
        rgb = (4.0767416621*l - 3.3077115913*s_m + .2309699292*s,
               -1.2684380046*l + 2.6097574011*s_m - .3413193965*s,
               -.0041960863*l - .7034186147*s_m + 1.7076147010*s)
        return [min(1, max(0, v)) for v in rgb]  # out-of-gamut colours are clipped
    h = c.lstrip("#")
    if len(h) == 3: h = "".join(x*2 for x in h)
    if not re.fullmatch(r"[0-9a-f]{6}", h): raise ValueError(f"unsupported colour: {c}")
    v = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [x/12.92 if x <= .04045 else ((x+.055)/1.055) ** 2.4 for x in v]

def ratio(a, b):
    y = sorted((sum(k*v for k, v in zip((.2126, .7152, .0722), lin_rgb(c))) for c in (a, b)), reverse=True)
    return (y[0] + .05) / (y[1] + .05)

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or len(args) % 2: sys.exit(__doc__)
    bad = 0
    for fg, bg in zip(args[::2], args[1::2]):
        r = ratio(fg, bg); bad += r < 4.5
        print(f"{fg} on {bg}: {r:.2f}:1  text {'pass' if r >= 4.5 else 'FAIL'}, large/UI {'pass' if r >= 3 else 'FAIL'}")
    sys.exit(1 if bad else 0)
