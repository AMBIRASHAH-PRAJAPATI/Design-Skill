#!/usr/bin/env python3
"""Screenshot a running page at several widths and themes and report basic problems.
usage: visual_audit.py URL [--out DIR] [--axe PATH/axe.min.js]"""
import argparse, json, pathlib, sys

CHECK = """() => {
 const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden'; };
 const id = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + ' ' + (e.textContent || '').trim().slice(0, 30);
 const controls = [...document.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,[role=button]')].filter(vis);
 const named = e => (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.getAttribute('title') || (e.labels && e.labels.length) || e.textContent.trim() || (e.querySelector('img[alt]:not([alt=""]),svg title')) || (['submit','button','reset'].includes(e.type) && e.value));
 return {
  overflowPx: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
  missingAlt: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src.slice(0, 80)),
  unnamed: controls.filter(e => !named(e)).map(id).slice(0, 20),
  smallTargets: controls.filter(e => { const r = e.getBoundingClientRect(); return getComputedStyle(e).display !== 'inline' && (r.width < 24 || r.height < 24); }).map(id).slice(0, 20),
  nativeControls: [...document.querySelectorAll('select,input[type=checkbox],input[type=radio],input[type=range],input[type=file],input[type=date]')].filter(e => vis(e) && getComputedStyle(e).opacity !== '0' && getComputedStyle(e).appearance !== 'none').map(id).slice(0, 20),
  h1Count: document.querySelectorAll('h1').length,
 };
}"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("--out", default="audit"); ap.add_argument("--axe"); ap.add_argument("--rtl", action="store_true", help="also render with dir=rtl")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright missing: pip install playwright && playwright install chromium"); return 2
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    runs = [(w, s, "no-preference") for w in (360, 390, 768, 1024, 1440, 1920) for s in ("light", "dark")]
    runs += [(390, "light", "reduce"), (320, "light", "no-preference")]
    if a.rtl:
        runs.append((390, "light", "rtl"))
    report, problems = [], 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width, scheme, motion in runs:
            ctx = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=scheme, reduced_motion="reduce" if motion == "reduce" else "no-preference",
                                      has_touch=width < 768, is_mobile=width < 768)
            page = ctx.new_page(); errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("requestfailed", lambda r: errors.append("request failed: " + r.url))
            page.on("response", lambda r: errors.append(f"HTTP {r.status}: {r.url}") if r.status >= 400 else None)
            page.add_init_script("window.__cls=0;try{new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true})}catch(e){}")
            page.goto(a.url, wait_until="load")
            if motion == "rtl":
                page.evaluate("document.documentElement.dir='rtl'")
            page.wait_for_timeout(1000)
            data = page.evaluate(CHECK); data["errors"] = errors; data["loadShift"] = round(page.evaluate("window.__cls"), 3)
            if a.axe:
                page.add_script_tag(path=a.axe)
                data["axe"] = page.evaluate("async () => (await axe.run()).violations.map(v => ({id: v.id, impact: v.impact, count: v.nodes.length}))")
            name = f"{width}-{scheme}" + ({"reduce": "-reduced", "rtl": "-rtl"}.get(motion, ""))
            page.screenshot(path=str(out / f"{name}.png"), full_page=True)
            bad = bool(data["overflowPx"] or data["missingAlt"] or data["unnamed"] or data["nativeControls"] or errors or data.get("axe") or data["loadShift"] > 0.1)
            problems += bad
            print(f"{name}: overflow={data['overflowPx']}px noAlt={len(data['missingAlt'])} unnamed={len(data['unnamed'])} small={len(data['smallTargets'])} native={len(data['nativeControls'])} errors={len(errors)} shift={data['loadShift']}")
            report.append({"run": name, **data}); ctx.close()
        browser.close()
    (out / "report.json").write_text(json.dumps(report, indent=2))
    print(f"\nScreenshots and report.json in {out}/. Open the images: these checks do not judge design.")
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
