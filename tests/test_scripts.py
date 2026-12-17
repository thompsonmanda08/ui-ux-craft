"""Tests for the bundled scripts. Standard library only: python -m unittest discover tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "ui-ux-craft")
SCRIPTS = os.path.join(SKILL, "scripts")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")


def run(script, *args):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args],
                          capture_output=True, text=True)


class AuditHtml(unittest.TestCase):
    def test_bad_fixture_reports_expected_rules(self):
        r = run("audit_html.py", os.path.join(FIXTURES, "bad.html"), "--json")
        self.assertEqual(r.returncode, 1)
        rules = {f["rule"] for f in json.loads(r.stdout)}
        for expected in ("html-lang", "zoom-disabled", "img-alt", "label", "no-accessible-name",
                         "click-non-interactive", "heading-order", "tiny-text", "reduced-motion",
                         "link-as-button", "vague-link", "animate-layout"):
            self.assertIn(expected, rules)

    def test_findings_have_file_and_line(self):
        r = run("audit_html.py", os.path.join(FIXTURES, "bad.html"), "--json")
        for f in json.loads(r.stdout):
            self.assertTrue(f["file"].endswith("bad.html"))
            self.assertGreaterEqual(f["line"], 1)
            self.assertIn(f["severity"], ("P0", "P1", "P2", "P3"))

    def test_good_fixture_is_clean(self):
        r = run("audit_html.py", os.path.join(FIXTURES, "good.html"), "--json")
        self.assertEqual(json.loads(r.stdout), [])
        self.assertEqual(r.returncode, 0)

    def test_accessible_name_and_zoom_edge_cases(self):
        html = ('<!doctype html><html lang="en"><head><title>t</title>'
                '<meta name="viewport" content="width=device-width, maximum-scale=1.5"></head><body><main><h1>t</h1>\n'
                '<button><img src="x.png" alt="Close" width="16" height="16"></button>\n'
                '<button><svg aria-label="Menu" role="img"></svg></button>\n'
                '<button><span aria-hidden="true">x</span></button>\n'
                '</main></body></html>')
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
            f.write(html)
        try:
            found = [(x["rule"], x["line"]) for x in json.loads(run("audit_html.py", f.name, "--json").stdout)]
        finally:
            os.unlink(f.name)
        # icon buttons named by alt/aria-label pass; maximum-scale=1.5 allows zoom; aria-hidden text is no name
        self.assertEqual(found, [("no-accessible-name", 4)])


    def test_dark_theme_needs_color_scheme(self):
        head = '<!doctype html><html lang="en"><head><title>t</title><meta name="viewport" content="width=device-width">'
        body = '</head><body><main><h1>t</h1></main></body></html>'
        cases = {
            "<style>@media (prefers-color-scheme: dark){body{background:#111}}</style>": True,
            "<style>:root{color-scheme:light dark}@media (prefers-color-scheme: dark){body{background:#111}}</style>": False,
            "<style>:root{color-scheme:light dark}.dark{background:#111}</style>": True,
            "<style>:root{color-scheme:light dark}.dark{color-scheme:dark;background:#111}</style>": False,
        }
        for css, flagged in cases.items():
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
                f.write(head + css + body)
            try:
                rules = [x["rule"] for x in json.loads(run("audit_html.py", f.name, "--json").stdout)]
            finally:
                os.unlink(f.name)
            self.assertEqual("color-scheme" in rules, flagged, css)


class Contrast(unittest.TestCase):
    def test_known_ratios(self):
        sys.path.insert(0, SCRIPTS)
        from contrast import ratio, suggest
        self.assertAlmostEqual(ratio("#000000", "#ffffff"), 21.0, places=1)
        self.assertAlmostEqual(ratio("#777777", "#ffffff"), 4.48, places=2)
        self.assertGreaterEqual(ratio(suggest("#999999", "#ffffff", 4.5), "#ffffff"), 4.5)

    def test_failing_pair_exits_nonzero(self):
        self.assertEqual(run("contrast.py", "#999", "#fff").returncode, 1)
        self.assertEqual(run("contrast.py", "#111", "#fff").returncode, 0)

    def test_alpha_colour_is_rejected_not_guessed(self):
        r = run("contrast.py", "#00000080", "#fff")
        self.assertEqual(r.returncode, 2)
        self.assertIn("alpha", r.stderr)
        self.assertNotIn("Traceback", r.stderr)


try:
    import playwright  # noqa: F401
    HAS_PLAYWRIGHT = True
except ImportError:
    HAS_PLAYWRIGHT = False


@unittest.skipUnless(HAS_PLAYWRIGHT, "Playwright not installed")
class Screenshot(unittest.TestCase):
    def test_labelled_checkbox_is_measured_by_its_label(self):
        html = ('<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width">'
                '<title>t</title></head><body><main><label style="display:flex;min-height:44px;align-items:center">'
                '<input type="checkbox" style="width:16px;height:16px"> I agree</label></main></body></html>')
        with tempfile.TemporaryDirectory() as out:
            page = os.path.join(out, "page.html")
            with open(page, "w", encoding="utf-8") as f:
                f.write(html)
            r = run("screenshot.py", page, "--widths", "375", "--out", out)
            self.assertEqual(json.loads(r.stdout)["results"][0]["targetsUnder24"], [], r.stdout)


class MakeTokens(unittest.TestCase):
    BRANDS = ["#1f5eff", "#e0a100", "#111111", "#ffffff", "#ff3b6b", "#00c2a8", "#7a3cff", "#0a7d32"]

    def test_every_brand_produces_passing_tokens(self):
        for brand in self.BRANDS:
            with self.subTest(brand=brand), tempfile.TemporaryDirectory() as out:
                r = run("make_tokens.py", "--brand", brand, "--out", out)
                self.assertEqual(r.returncode, 0, r.stdout)
                self.assertTrue(os.path.exists(os.path.join(out, "tokens.css")))
                palette = os.path.join(out, "tokens.json")
                check = run("contrast.py", "--palette", palette)
                self.assertEqual(check.returncode, 0, check.stdout)
                self.assertNotIn("FAIL", check.stdout)
                with open(os.path.join(out, "tokens.css"), encoding="utf-8") as f:
                    self.assertIn('[data-theme="dark"] { color-scheme: dark; }', f.read())


class SkillStructure(unittest.TestCase):
    def test_frontmatter_and_links(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
            text = f.read()
        self.assertTrue(text.startswith("---\nname: ui-ux-craft\n"))
        description = [l for l in text.splitlines() if l.startswith("description:")][0]
        self.assertLessEqual(len(description), 1024 + len("description: "))
        self.assertLess(len(text.splitlines()), 200, "Keep SKILL.md lean; move depth to references/")
        import re
        for path in set(re.findall(r"`((?:references|scripts|assets)/[\w.\-/]+)`", text)):
            self.assertTrue(os.path.exists(os.path.join(SKILL, path)), f"SKILL.md links to missing {path}")
        for name in os.listdir(os.path.join(SKILL, "references")):
            self.assertIn(f"references/{name}", text, f"{name} is not in the reference map")

    def test_commands_have_frontmatter(self):
        commands = os.path.join(SKILL, "..", "..", "commands")
        for name in ("audit.md", "restyle.md", "stress.md", "tokens.md", "explore.md"):
            with open(os.path.join(commands, name), encoding="utf-8") as f:
                text = f.read()
            self.assertTrue(text.startswith("---\ndescription: "), name)
            self.assertIn("$ARGUMENTS", text, name)


if __name__ == "__main__":
    unittest.main()
