#!/usr/bin/env python3
"""Render a page at several widths, save screenshots, and measure real layout problems.

Requires Playwright (pip install playwright && playwright install chromium).
The only thing this script opens is the URL or file you pass in.

Usage:
  python screenshot.py page.html --widths 375 768 1280 --out ./shots
  python screenshot.py http://localhost:3000/dashboard --dark --reduced-motion

For each width it saves <out>/<name>-<width>.png and reports:
  - horizontal overflow (page wider than the viewport) and the elements causing it
  - tap targets smaller than 24px (fail) or 44px (warn, touch widths only)
  - rendered text smaller than 12px
  - images without alt, inputs without an accessible name
  - console errors and failed requests
Prints a JSON report. Exit 1 if overflow, <24px targets, or console errors exist.
Then LOOK at the screenshots; numbers do not judge hierarchy or taste.
"""
import argparse
import json
import os
import re
import sys

MEASURE_JS = r"""
() => {
  const vw = document.documentElement.clientWidth;
  const visible = el => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0';
  };
  const describe = el => {
    let d = el.tagName.toLowerCase();
    if (el.id) d += '#' + el.id;
    if (el.className && typeof el.className === 'string') d += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    const t = (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 30);
    return t ? d + ' "' + t + '"' : d;
  };
  const overflowing = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > vw + 1 || r.left < -1) { overflowing.push(describe(el)); if (overflowing.length >= 8) break; }
  }
  const small = [], cramped = [];
  const sel = 'a[href], button, input:not([type=hidden]), select, textarea, [role=button], [role=link], [role=tab], [role=checkbox], [role=switch], [tabindex]:not([tabindex="-1"])';
  for (const el of document.querySelectorAll(sel)) {
    if (!visible(el)) continue;
    const s = getComputedStyle(el);
    if (el.tagName === 'A' && s.display === 'inline') continue;  // inline text links are exempt
    // a checkbox or radio is hit through its label, so measure the label
    const box = (el.type === 'checkbox' || el.type === 'radio') && el.labels && el.labels.length ? el.labels[0] : el;
    const r = box.getBoundingClientRect();
    const size = Math.round(r.width) + 'x' + Math.round(r.height);
    if (r.width < 24 || r.height < 24) small.push(describe(el) + ' ' + size);
    else if (r.width < 44 || r.height < 44) cramped.push(describe(el) + ' ' + size);
  }
  let tiny = 0;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (!n.textContent.trim() || !n.parentElement || !visible(n.parentElement)) continue;
    if (parseFloat(getComputedStyle(n.parentElement).fontSize) < 12) tiny++;
  }
  const unnamed = [];
  for (const el of document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea')) {
    const named = el.labels && el.labels.length || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.title;
    if (!named) unnamed.push(describe(el));
  }
  return {
    viewport: vw,
    scrollWidth: document.documentElement.scrollWidth,
    horizontalOverflow: document.documentElement.scrollWidth > vw + 1,
    overflowingElements: overflowing,
    targetsUnder24: small.slice(0, 20),
    targetsUnder44: cramped.slice(0, 20),
    tinyTextNodes: tiny,
    imagesWithoutAlt: [...document.querySelectorAll('img:not([alt])')].length,
    inputsWithoutName: unnamed.slice(0, 20),
    h1Count: document.querySelectorAll('h1').length,
    lang: document.documentElement.lang || null,
  };
}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="URL or path to an HTML file")
    ap.add_argument("--widths", nargs="+", type=int, default=[375, 768, 1280])
    ap.add_argument("--height", type=int, default=800)
    ap.add_argument("--out", default="./shots")
    ap.add_argument("--dark", action="store_true", help="emulate prefers-color-scheme: dark")
    ap.add_argument("--reduced-motion", action="store_true")
    ap.add_argument("--viewport-only", action="store_true", help="do not capture the full page")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({"error": "Playwright is not installed. Run: pip install playwright && playwright install chromium. "
                                   "Until then, review the code against references/audit-rubric.md and say the render check was not run."}))
        sys.exit(2)

    target = args.target
    if not re.match(r"^https?://", target):
        target = "file://" + os.path.abspath(target)
    name = re.sub(r"[^a-zA-Z0-9]+", "-", os.path.splitext(os.path.basename(args.target.rstrip("/")))[0]).strip("-") or "page"
    os.makedirs(args.out, exist_ok=True)

    report = {"target": args.target, "results": []}
    bad = False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width in args.widths:
            ctx = browser.new_context(
                viewport={"width": width, "height": args.height},
                color_scheme="dark" if args.dark else "light",
                reduced_motion="reduce" if args.reduced_motion else "no-preference",
                has_touch=width <= 820, is_mobile=width <= 480,
            )
            page = ctx.new_page()
            errors, failed = [], []
            page.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)[:200]))
            page.on("requestfailed", lambda r: failed.append(r.url[:120]))
            try:
                page.goto(target, wait_until="networkidle", timeout=20000)
            except Exception:
                try:
                    page.goto(target, wait_until="load", timeout=20000)
                except Exception as exc:
                    report["results"].append({"width": width, "error": str(exc)[:200]})
                    bad = True
                    ctx.close()
                    continue
            shot = os.path.join(args.out, f"{name}-{width}{'-dark' if args.dark else ''}.png")
            page.screenshot(path=shot, full_page=not args.viewport_only)
            m = page.evaluate(MEASURE_JS)
            if width > 820:
                m["targetsUnder44"] = []  # pointer layouts: 24px minimum applies
            m.update({"width": width, "screenshot": shot, "consoleErrors": errors[:10], "failedRequests": failed[:10]})
            report["results"].append(m)
            if m["horizontalOverflow"] or m["targetsUnder24"] or errors:
                bad = True
            ctx.close()
        browser.close()

    print(json.dumps(report, indent=2))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
