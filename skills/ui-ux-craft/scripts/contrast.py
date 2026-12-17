#!/usr/bin/env python3
"""WCAG 2.x contrast checker with fix suggestions. Standard library only.

Usage:
  python contrast.py "#6b7280" "#ffffff"          # one pair
  python contrast.py --palette tokens.json        # check pairs in a file
  python contrast.py "#999" "#fff" --target 4.5    # suggest nearest passing colour

Palette file format (JSON):
  {"pairs": [["text", "#14181f", "#ffffff"], ["muted", "#6b7280", "#f6f7f9", 4.5]]}
  The optional 4th value is the required ratio (default 4.5).
  scripts/make_tokens.py writes this file for you.

Thresholds: 4.5 normal text, 3.0 large text (24px+, or 18.66px+ bold) and UI
components/graphics, 7.0 AAA normal text. Exit 1 if any pair fails.
"""
import argparse
import colorsys
import json
import sys


def parse(c):
    c = c.strip().lstrip("#")
    if len(c) in (4, 8):
        raise ValueError(f"'#{c}' has an alpha channel; blend it onto its background first, then check the solid colour.")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) != 6:
        raise ValueError(f"Unsupported colour '{c}'. Use #rgb or #rrggbb.")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)


def luminance(rgb):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = luminance(parse(fg)), luminance(parse(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def suggest(fg, bg, target):
    """Nearest colour (same hue and saturation) to fg that meets target on bg."""
    r, g, b = (v / 255 for v in parse(fg))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    best = None
    for step in range(0, 101):
        for direction in (-1, 1):
            nl = l + direction * step / 100
            if not 0 <= nl <= 1:
                continue
            cand = to_hex(tuple(v * 255 for v in colorsys.hls_to_rgb(h, nl, s)))
            if ratio(cand, bg) >= target:
                best = cand
                break
        if best:
            break
    return best


def verdict(r):
    tags = []
    tags.append("AA text" if r >= 4.5 else "fails AA text")
    tags.append("AA large/UI" if r >= 3 else "fails AA large/UI")
    if r >= 7:
        tags.append("AAA text")
    return ", ".join(tags)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fg", nargs="?")
    ap.add_argument("bg", nargs="?")
    ap.add_argument("--target", type=float, default=4.5)
    ap.add_argument("--palette", help="JSON file with pairs")
    args = ap.parse_args()

    failed = False
    if args.palette:
        with open(args.palette, encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("pairs", []):
            name, fg, bg = item[:3]
            need = float(item[3]) if len(item) > 3 else 4.5
            r = ratio(fg, bg)
            ok = r >= need
            failed |= not ok
            line = f"{'PASS' if ok else 'FAIL'}  {r:5.2f}:1 (needs {need})  {name}: {fg} on {bg}"
            if not ok:
                line += f"  -> try {suggest(fg, bg, need)}"
            print(line)
    elif args.fg and args.bg:
        r = ratio(args.fg, args.bg)
        print(f"{args.fg} on {args.bg}: {r:.2f}:1  ({verdict(r)})")
        if r < args.target:
            failed = True
            print(f"Nearest passing foreground for {args.target}:1 -> {suggest(args.fg, args.bg, args.target)}")
    else:
        ap.print_help()
        sys.exit(2)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:  # bad colour input: exit 2, so it is not mistaken for a contrast failure
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)
