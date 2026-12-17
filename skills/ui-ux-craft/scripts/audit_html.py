#!/usr/bin/env python3
"""Static UI/UX + accessibility audit for HTML files (and JSX/TSX, best effort).

Standard library only. No network access. Reads files, prints findings.

Usage:
  python audit_html.py page.html [more files...] [--json] [--fail-on P1]

Findings are reported as  file:line  SEVERITY  rule-id  message
Exit code is 1 if any finding is at or above --fail-on (default P1), else 0.
This catches the mechanical problems; it does not replace a rendered check
(scripts/screenshot.py) or a keyboard walk-through.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser

SEV_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "source", "track", "wbr"}
FORM_CONTROLS = {"input", "select", "textarea"}
NON_LABELLED_INPUT_TYPES = {"hidden", "submit", "button", "reset", "image"}
VAGUE_LINK_TEXT = {"click here", "here", "read more", "more", "learn more", "link"}


class Auditor(HTMLParser):
    def __init__(self, path, jsx=False):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.jsx = jsx
        self.findings = []
        self.stack = []  # (tag, attrs, line, text_parts, has_labelled_child)
        self.label_for = set()
        self.ids = {}
        self.controls = []  # (attrs, line, inside_label)
        self.headings = []  # (level, line)
        self.has_html_lang = None
        self.viewport = None
        self.has_title = False
        self.has_main = False
        self.css_chunks = []  # (css, start_line)
        self.in_style = False
        self.style_line = 0
        self.inline_styles = []

    # helpers ---------------------------------------------------------
    def add(self, line, sev, rule, msg):
        self.findings.append(dict(file=self.path, line=line, severity=sev, rule=rule, message=msg))

    def attr(self, attrs, name):
        name = name.lower()
        for k, v in attrs:
            if k.lower() == name:
                return "" if v is None else v
        return None

    def inside(self, tag):
        return any(t[0] == tag for t in self.stack)

    # parser hooks ----------------------------------------------------
    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        line = self.getpos()[0]
        a = lambda n: self.attr(attrs, n)

        if a("id"):
            self.ids[a("id")] = line
        style = a("style")
        if style:
            self.inline_styles.append((style, line))

        if tag == "html":
            self.has_html_lang = bool(a("lang"))
        elif tag == "meta" and (a("name") or "").lower() == "viewport":
            self.viewport = (a("content") or "", line)
        elif tag == "title":
            self.has_title = True
        elif tag == "main" or a("role") == "main":
            self.has_main = True
        elif tag == "style":
            self.in_style = True
            self.style_line = line
        elif tag == "label" and a("for"):
            self.label_for.add(a("for"))

        if tag == "img":
            if a("alt") is None and a("aria-hidden") != "true" and a("role") not in ("presentation", "none"):
                self.add(line, "P1", "img-alt", "<img> has no alt attribute (use alt=\"\" if decorative).")
            if a("width") is None and a("height") is None and "aspect-ratio" not in (style or ""):
                self.add(line, "P3", "img-dimensions", "<img> without width/height or aspect-ratio can cause layout shift.")

        if tag in FORM_CONTROLS:
            typ = (a("type") or "text").lower()
            if not (tag == "input" and typ in NON_LABELLED_INPUT_TYPES):
                self.controls.append((attrs, line, self.inside("label")))
            if tag == "input":
                name = (a("name") or a("id") or "").lower()
                if typ == "text" and re.search(r"e-?mail", name):
                    self.add(line, "P3", "input-type", "Email field uses type=text; use type=email for the right mobile keyboard.")
                if typ == "text" and re.search(r"phone|tel|mobile|msisdn", name):
                    self.add(line, "P3", "input-type", "Phone field uses type=text; use type=tel.")
                if typ in ("text", "email", "tel", "password") and a("autocomplete") is None and name:
                    self.add(line, "P3", "autocomplete", f"Input '{name}' has no autocomplete token; autofill speeds up forms.")

        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append((int(tag[1]), line))

        if a("tabindex") and a("tabindex").lstrip("-").isdigit() and int(a("tabindex")) > 0:
            self.add(line, "P2", "tabindex-positive", "Positive tabindex breaks natural focus order.")

        onclick = a("onclick")
        if onclick is not None and tag in ("div", "span", "li", "td", "img", "p"):
            if a("role") is None or a("tabindex") is None:
                self.add(line, "P1", "click-non-interactive",
                         f"<{tag}> has a click handler but no role/tabindex; use <button> or <a>.")

        if tag == "a":
            href = a("href")
            if href in ("#", "javascript:void(0)", "javascript:;"):
                self.add(line, "P2", "link-as-button", "Link with href='#' acts as a button; use <button>.")
            if a("target") == "_blank" and "noopener" not in (a("rel") or ""):
                self.add(line, "P3", "target-blank", "target=_blank without rel=noopener.")

        if a("aria-hidden") == "true" and (a("tabindex") == "0" or tag in ("button", "a", "input")):
            self.add(line, "P1", "aria-hidden-focusable", "Focusable element is aria-hidden.")

        # a child with alt or aria-label names its parent (icon-only buttons and links)
        if self.stack and a("aria-hidden") != "true" and (
                (tag == "img" and a("alt")) or a("aria-label") or a("aria-labelledby")):
            self.stack[-1][4] = True

        if tag not in VOID:
            self.stack.append([tag, attrs, line, [], False])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag.lower() not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "style":
            self.in_style = False
        # pop to matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                node = self.stack[i]
                del self.stack[i:]
                self._close(node)
                hidden = self.attr(node[1], "aria-hidden") == "true"  # not part of the accessible name
                if self.stack and not hidden and (node[4] or "".join(node[3]).strip()):
                    self.stack[-1][3].append(" ".join(node[3]))
                    if node[4]:
                        self.stack[-1][4] = True
                return

    def handle_data(self, data):
        if self.in_style:
            self.css_chunks.append((data, self.style_line))
            return
        if self.stack:
            self.stack[-1][3].append(data)

    def _close(self, node):
        tag, attrs, line, text, has_named_child = node
        a = lambda n: self.attr(attrs, n)
        text = re.sub(r"\s+", " ", "".join(text)).strip()
        named = bool(text) or a("aria-label") or a("aria-labelledby") or a("title") or has_named_child
        if tag in ("button", "a") and not named:
            self.add(line, "P1", "no-accessible-name",
                     f"<{tag}> has no accessible name (add text, aria-label, or visually hidden text).")
        if tag == "a" and text.lower() in VAGUE_LINK_TEXT:
            self.add(line, "P3", "vague-link", f"Link text '{text}' is vague out of context.")
        if tag == "button" and text.lower() in ("submit", "ok", "click", "go"):
            self.add(line, "P3", "vague-button", f"Button text '{text}' is generic; use a specific verb + object.")
        if tag == "title" and not text:
            self.has_title = False

    # final checks ----------------------------------------------------
    def finish(self, raw):
        if not self.jsx:
            if self.has_html_lang is False or (self.has_html_lang is None and "<html" in raw.lower()):
                self.add(1, "P1", "html-lang", "<html> is missing a lang attribute.")
            if "<html" in raw.lower() or "<head" in raw.lower():
                if self.viewport is None:
                    self.add(1, "P1", "viewport", "No viewport meta tag; mobile rendering will be broken.")
                if not self.has_title:
                    self.add(1, "P2", "title", "Page has no non-empty <title>.")
                if not self.has_main:
                    self.add(1, "P2", "landmark-main", "No <main> landmark.")
        if self.viewport:
            content, line = self.viewport
            if re.search(r"user-scalable\s*=\s*(no|0)", content) or re.search(r"maximum-scale\s*=\s*1(\.0+)?(?![\d.])", content):
                self.add(line, "P1", "zoom-disabled", "Viewport disables zoom; people with low vision cannot enlarge text.")

        # labels
        for attrs, line, inside_label in self.controls:
            a = lambda n: self.attr(attrs, n)
            cid = a("id")
            if inside_label or (cid and cid in self.label_for) or a("aria-label") or a("aria-labelledby") or a("title"):
                continue
            hint = " (placeholder is not a label)" if a("placeholder") else ""
            self.add(line, "P1", "label", f"Form control has no label{hint}.")

        # headings
        levels = [h for h, _ in self.headings]
        if self.headings and not self.jsx:
            h1s = [ln for h, ln in self.headings if h == 1]
            if not h1s:
                self.add(self.headings[0][1], "P2", "heading-h1", "No <h1> on the page.")
            elif len(h1s) > 1:
                self.add(h1s[1], "P3", "heading-multiple-h1", "More than one <h1>.")
        prev = None
        for level, line in self.headings:
            if prev is not None and level > prev + 1:
                self.add(line, "P2", "heading-order", f"Heading jumps from h{prev} to h{level}.")
            prev = level

        self._css_checks()
        # a dark theme without color-scheme leaves native fields, scrollbars and the load flash light
        toggle = re.search(r"\.dark\b|data-theme\s*=\s*[\"']?dark", raw)
        media = re.search(r"prefers-color-scheme\s*:\s*dark", raw)
        if toggle and not re.search(r"(?<![\w-])color-scheme\s*:\s*dark\b", raw):
            self.add(raw[:toggle.start()].count("\n") + 1, "P2", "color-scheme",
                     "Dark theme toggle without color-scheme:dark on its selector; native inputs, selects "
                     "and scrollbars stay light when the user picks dark.")
        elif media and not toggle and not re.search(r"(?<![\w-])color-scheme\s*:|name=[\"']?color-scheme", raw):
            self.add(raw[:media.start()].count("\n") + 1, "P2", "color-scheme",
                     "Dark theme without color-scheme; add :root{color-scheme:light dark} so native "
                     "inputs, selects and scrollbars follow it.")

    def _css_checks(self):
        sources = list(self.css_chunks) + self.inline_styles
        css_all = "\n".join(c for c, _ in sources)
        if not css_all.strip():
            return
        line_of = lambda chunk_line, chunk, idx: chunk_line + chunk[:idx].count("\n")

        has_focus_visible = ":focus-visible" in css_all or ":focus" in css_all.replace(":focus-visible", "")
        for css, base in sources:
            for m in re.finditer(r"outline\s*:\s*(none|0)\b", css):
                if not has_focus_visible:
                    self.add(line_of(base, css, m.start()), "P1", "focus-removed",
                             "outline removed with no :focus/:focus-visible replacement.")
            for m in re.finditer(r"font-size\s*:\s*([\d.]+)px", css):
                px = float(m.group(1))
                if px < 12:
                    self.add(line_of(base, css, m.start()), "P2", "tiny-text", f"font-size {px:g}px is too small to read comfortably.")
            for m in re.finditer(r"z-index\s*:\s*(\d+)", css):
                if int(m.group(1)) >= 1000:
                    self.add(line_of(base, css, m.start()), "P3", "z-index", f"z-index {m.group(1)}; use a small z-index scale token.")

        animated = re.search(r"(@keyframes|animation\s*:|transition\s*:)", css_all)
        if animated and "prefers-reduced-motion" not in css_all:
            self.add(self.css_chunks[0][1] if self.css_chunks else 1, "P2", "reduced-motion",
                     "Animations/transitions present without a prefers-reduced-motion rule.")

        anim_props = re.findall(r"transition\s*:\s*([^;}]+)", css_all)
        for value in anim_props:
            if re.search(r"\b(width|height|top|left|right|bottom|margin|padding)\b", value):
                self.add(1, "P3", "animate-layout", f"Transition on layout property ({value.strip()[:40]}); prefer transform/opacity.")
                break

        sizes = set(re.findall(r"font-size\s*:\s*([^;}{]+)", css_all))
        if len(sizes) > 8:
            self.add(1, "P3", "type-scale", f"{len(sizes)} distinct font-size values; consolidate into a type scale.")
        hexes = set(h.lower() for h in re.findall(r"#[0-9a-fA-F]{3,8}\b", css_all))
        uses_vars = "var(--" in css_all
        if len(hexes) > 12 and not uses_vars:
            self.add(1, "P3", "hardcoded-colors", f"{len(hexes)} hard-coded colours and no CSS variables; use colour tokens.")
        radii = set(re.findall(r"border-radius\s*:\s*([^;}{]+)", css_all))
        if len(radii) > 4:
            self.add(1, "P3", "radius-scale", f"{len(radii)} distinct border-radius values; use one radius family.")
        important = css_all.count("!important")
        if important > 10:
            self.add(1, "P3", "important", f"{important} uses of !important suggest specificity problems.")


def audit(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    jsx = path.endswith((".jsx", ".tsx"))
    src = raw
    if jsx:
        # crude JSX normalisation: className -> class, onClick -> onclick, drop {expressions} in attrs
        src = re.sub(r"\bclassName=", "class=", src)
        src = re.sub(r"\bhtmlFor=", "for=", src)
        src = re.sub(r"=\{[^{}]*\}", '="x"', src)
    auditor = Auditor(path, jsx=jsx)
    try:
        auditor.feed(src)
        auditor.close()
    except Exception as exc:  # malformed markup should not crash the audit
        auditor.add(1, "P3", "parse", f"Parser stopped early: {exc}")
    auditor.finish(raw)
    return sorted(auditor.findings, key=lambda f: (SEV_ORDER[f["severity"]], f["line"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--fail-on", default="P1", choices=list(SEV_ORDER), help="exit 1 at or above this severity")
    args = ap.parse_args()

    findings = []
    for p in args.files:
        findings.extend(audit(p))

    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']}  {f['severity']}  {f['rule']}  {f['message']}")
        counts = {s: sum(1 for f in findings if f["severity"] == s) for s in SEV_ORDER}
        print(f"\n{len(findings)} findings  " + "  ".join(f"{s}:{n}" for s, n in counts.items()))
        print("Static checks only. Also run scripts/screenshot.py and a keyboard pass.")

    threshold = SEV_ORDER[args.fail_on]
    sys.exit(1 if any(SEV_ORDER[f["severity"]] <= threshold for f in findings) else 0)


if __name__ == "__main__":
    main()
