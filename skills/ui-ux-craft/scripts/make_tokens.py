#!/usr/bin/env python3
"""Generate a contrast-gated design token set from one brand colour.

Standard library only. No network access. Writes tokens.css and tokens.json.

Usage:
  python make_tokens.py --brand "#1f5eff" --out ./design
  python make_tokens.py --brand "#e0a100" --out ./design --no-dark

What you get:
  - accent ramp (50..900), brand-tinted neutral ramp, semantic colours
  - role tokens for light and dark themes (bg, surface, text, border, accent...)
  - type, spacing, radius, shadow and motion scales
  - tokens.json including the colour pairs that scripts/contrast.py can re-check

Gate: every text, control and focus pair is measured against WCAG thresholds.
If any pair fails, nothing is written and the exit code is 1. A design system
that fails contrast should not exist on disk.
"""
import argparse
import colorsys
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contrast import parse, ratio, to_hex  # noqa: E402


def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, max(0, min(1, l)), max(0, min(1, s)))
    return to_hex((r * 255, g * 255, b * 255))


def to_hsl(hex_colour):
    r, g, b = (v / 255 for v in parse(hex_colour))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def solve(h, s, start_l, bg, target, direction):
    """Move lightness from start_l in `direction` (+1 lighter, -1 darker) until target contrast on bg."""
    l = start_l
    for _ in range(200):
        c = hsl(h, s, l)
        if ratio(c, bg) >= target:
            return c
        l += direction * 0.005
        if not 0 <= l <= 1:
            break
    return hsl(h, s, 0.0 if direction < 0 else 1.0)


def on_colour(bg):
    """Black-ish or white text, whichever contrasts more with bg."""
    dark, light = "#0b0d12", "#ffffff"
    return dark if ratio(dark, bg) >= ratio(light, bg) else light


def build_theme(h, s, dark):
    ns = min(s, 0.10)  # neutral saturation: a hint of the brand hue
    if dark:
        bg, surface, raised = hsl(h, ns, 0.07), hsl(h, ns, 0.10), hsl(h, ns, 0.14)
        border_soft = hsl(h, ns, 0.22)
        text = hsl(h, ns, 0.93)
        direction = +1
        start = 0.60
    else:
        bg, surface, raised = "#ffffff", hsl(h, ns, 0.965), "#ffffff"
        border_soft = hsl(h, ns, 0.88)
        text = hsl(h, ns, 0.10)
        direction = -1
        start = 0.50

    worst_bg = surface if not dark else raised  # hardest background for text
    muted = solve(h, ns, 0.62 if dark else 0.45, worst_bg, 4.6, direction)
    border_strong = solve(h, ns, 0.40 if dark else 0.62, bg, 3.05, direction)  # input boundaries
    sat = min(max(s, 0.35), 0.90)
    accent = solve(h, sat, to_hsl(hsl(h, sat, start))[2], bg, 4.6, direction)       # buttons, fills
    accent_text = solve(h, sat, start, worst_bg, 4.6, direction)                    # links, text
    hover_l = to_hsl(accent)[2] + (-0.07 if not dark else 0.07)
    accent_hover = hsl(h, sat, hover_l)
    focus = solve(h, sat, start, worst_bg, 3.1, direction)

    def tint(hue):
        return hsl(hue, 0.55, 0.16 if dark else 0.95)

    def semantic(hue, sat_):
        # the tinted background is the hardest surface this colour sits on, so solve against it
        c = solve(hue, sat_, start, tint(hue), 4.6, direction)
        return c if ratio(c, worst_bg) >= 4.6 else solve(hue, sat_, to_hsl(c)[2], worst_bg, 4.6, direction)

    success, warning, danger, info = semantic(145, 0.65), semantic(36, 0.90), semantic(4, 0.75), semantic(212, 0.75)
    roles = {
        "bg": bg, "surface": surface, "surface-raised": raised,
        "text": text, "text-muted": muted,
        "border": border_soft, "border-strong": border_strong,
        "accent": accent, "accent-hover": accent_hover, "on-accent": on_colour(accent),
        "accent-text": accent_text, "focus": focus,
        "success": success, "warning": warning, "danger": danger, "info": info,
        "success-bg": tint(145), "warning-bg": tint(36), "danger-bg": tint(4), "info-bg": tint(212),
        "on-danger": on_colour(danger),
    }
    name = "dark" if dark else "light"
    pairs = [
        [f"{name}: text on bg", roles["text"], bg, 7.0],
        [f"{name}: text on surface", roles["text"], surface, 7.0],
        [f"{name}: muted text on bg", muted, bg, 4.5],
        [f"{name}: muted text on surface", muted, surface, 4.5],
        [f"{name}: muted text on raised", muted, raised, 4.5],
        [f"{name}: link/accent text on bg", accent_text, bg, 4.5],
        [f"{name}: link/accent text on surface", accent_text, surface, 4.5],
        [f"{name}: button label on accent", roles["on-accent"], accent, 4.5],
        [f"{name}: button label on accent hover", on_colour(accent_hover), accent_hover, 4.5],
        [f"{name}: accent fill against bg", accent, bg, 3.0],
        [f"{name}: input border on bg", border_strong, bg, 3.0],
        [f"{name}: focus ring on bg", focus, bg, 3.0],
        [f"{name}: focus ring on surface", focus, surface, 3.0],
        [f"{name}: label on danger", roles["on-danger"], danger, 4.5],
    ]
    for key in ("success", "warning", "danger", "info"):
        pairs.append([f"{name}: {key} text on bg", roles[key], bg, 4.5])
        pairs.append([f"{name}: {key} text on its tint", roles[key], roles[f"{key}-bg"], 4.5])
    roles["on-accent-hover"] = on_colour(accent_hover)
    return roles, pairs


SCALES = {
    "text-xs": ".75rem", "text-sm": ".875rem", "text-base": "1rem", "text-lg": "1.25rem",
    "text-xl": "1.5625rem", "text-2xl": "1.953rem", "text-3xl": "2.441rem",
    "leading-tight": "1.2", "leading-normal": "1.5", "leading-relaxed": "1.65",
    "space-1": ".25rem", "space-2": ".5rem", "space-3": ".75rem", "space-4": "1rem",
    "space-6": "1.5rem", "space-8": "2rem", "space-12": "3rem", "space-16": "4rem",
    "radius-sm": "6px", "radius-md": "10px", "radius-lg": "16px", "radius-full": "999px",
    "shadow-sm": "0 1px 2px rgb(16 24 40 / .06)", "shadow-md": "0 4px 12px rgb(16 24 40 / .10)",
    "shadow-lg": "0 12px 32px rgb(16 24 40 / .16)",
    "ease-out": "cubic-bezier(.2,.8,.2,1)", "dur-fast": "120ms", "dur-base": "200ms", "dur-slow": "320ms",
    "target-min": "44px", "measure": "65ch",
}
RAMP_L = {50: .97, 100: .93, 200: .86, 300: .76, 400: .64, 500: .52, 600: .43, 700: .35, 800: .27, 900: .18}


def css_block(selector, values, indent="  "):
    body = "\n".join(f"{indent}--{k}: {v};" for k, v in values.items())
    return f"{selector} {{\n{body}\n}}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--brand", required=True, help="brand colour, e.g. #1f5eff")
    ap.add_argument("--out", default=".", help="output directory")
    ap.add_argument("--no-dark", action="store_true", help="skip the dark theme")
    args = ap.parse_args()

    h, s, _ = to_hsl(args.brand)
    sat = min(max(s, 0.35), 0.90)
    ramps = {f"accent-{k}": hsl(h, sat, l) for k, l in RAMP_L.items()}
    ramps.update({f"neutral-{k}": hsl(h, min(s, 0.10), l) for k, l in RAMP_L.items()})

    light, pairs = build_theme(h, s, dark=False)
    themes = {"light": light}
    if not args.no_dark:
        dark, dark_pairs = build_theme(h, s, dark=True)
        themes["dark"] = dark
        pairs += dark_pairs

    failures = [(n, fg, bg, need, ratio(fg, bg)) for n, fg, bg, need in pairs if ratio(fg, bg) < need]
    print(f"Brand {args.brand}  (hue {h:.0f}, saturation {s:.0%})")
    for n, fg, bg, need in pairs:
        r = ratio(fg, bg)
        print(f"  {'PASS' if r >= need else 'FAIL'}  {r:5.2f}:1 (needs {need})  {n}")
    if failures:
        print(f"\n{len(failures)} pair(s) fail contrast. Nothing written. Adjust the brand colour or fix the generator.")
        sys.exit(1)

    os.makedirs(args.out, exist_ok=True)
    css = ["/* Generated by scripts/make_tokens.py. Every text, control and focus pair passed WCAG contrast. */",
           css_block(":root", {**SCALES, **ramps, **light})]
    if "dark" in themes:
        css.append("@media (prefers-color-scheme: dark) {\n" +
                   css_block("  :root:not([data-theme=\"light\"])", themes["dark"], "    ") + "\n}")
        css.append(css_block(':root[data-theme="dark"]', themes["dark"]))
        # native inputs, selects and scrollbars follow color-scheme, not our variables
        css.append(':root { color-scheme: light dark; }\n'
                   ':root[data-theme="light"] { color-scheme: light; }\n'
                   ':root[data-theme="dark"] { color-scheme: dark; }')
    css.append("@media (prefers-reduced-motion: reduce) {\n  :root { --dur-fast: 1ms; --dur-base: 1ms; --dur-slow: 1ms; }\n}")
    css.append(":focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }")
    with open(os.path.join(args.out, "tokens.css"), "w", encoding="utf-8") as f:
        f.write("\n\n".join(css) + "\n")
    with open(os.path.join(args.out, "tokens.json"), "w", encoding="utf-8") as f:
        json.dump({"brand": args.brand, "scales": SCALES, "ramps": ramps, "themes": themes, "pairs": pairs}, f, indent=2)
    print(f"\nAll {len(pairs)} pairs pass. Wrote {os.path.join(args.out, 'tokens.css')} and tokens.json")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:  # bad colour input: exit 2, so it is not mistaken for a contrast failure
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)
