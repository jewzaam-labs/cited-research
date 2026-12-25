"""Tests for scripts/check-links.py (stdlib unittest, no extra dependencies)."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).resolve().parent.parent / "scripts" / "check-links.py"
)
check_links = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(check_links)


class HeadingToAnchorTest(unittest.TestCase):
    def test_slug_cases(self):
        cases = {
            "Hello World": "hello-world",
            "`code` and **bold**": "code-and-bold",
            "[Link](http://x.y) text": "link-text",
            "What's new?": "whats-new",
        }
        for heading, anchor in cases.items():
            self.assertEqual(check_links.heading_to_anchor(heading), anchor)


class CheckFileTest(unittest.TestCase):
    def run_check(self, files, name="a.md"):
        with tempfile.TemporaryDirectory() as tmp:
            for fname, text in files.items():
                (Path(tmp) / fname).write_text(text, encoding="utf-8")
            return check_links.check_file(Path(tmp) / name)

    def test_valid_links_pass(self):
        files = {"a.md": "# Top\n[b](b.md#sec) [self](#top) [web](https://x.y)\n", "b.md": "## Sec\n"}
        self.assertEqual(self.run_check(files), [])

    def test_broken_file(self):
        errors = self.run_check({"a.md": "[x](missing.md)\n"})
        self.assertEqual([e[3] for e in errors], ["file/dir not found"])

    def test_broken_anchor(self):
        errors = self.run_check({"a.md": "[x](b.md#nope) [y](#nope)\n", "b.md": "# B\n"})
        self.assertEqual([e[3] for e in errors], ["anchor not found"] * 2)

    def test_code_is_skipped(self):
        text = "```\n[x](missing.md)\n```\n`[y](missing.md)`\n"
        self.assertEqual(self.run_check({"a.md": text}), [])


if __name__ == "__main__":
    unittest.main()
