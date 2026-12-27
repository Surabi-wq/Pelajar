"""Regression tests for changelog section formatting."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = ROOT / "CHANGELOG.md"


class ChangelogFormatTests(unittest.TestCase):
    def test_unreleased_section_uses_real_markdown_lines(self):
        lines = CHANGELOG.read_text(encoding="utf-8").splitlines()
        heading_indices = [
            index for index, line in enumerate(lines)
            if line.startswith("## [Unreleased]")
        ]
        if not heading_indices:
            return

        heading_index = heading_indices[0]
        self.assertRegex(
            lines[heading_index],
            r"^## \[Unreleased\](?:\s+[—-].*)?$",
            "Unreleased heading must be a standalone Markdown heading; "
            "literal escaped newlines must not be embedded in it",
        )

        following = lines[heading_index + 1 :]
        self.assertTrue(following, "Unreleased section must contain content")
        self.assertEqual(following[0], "", "Expected a blank line after the heading")
        self.assertTrue(
            any(line.startswith("### ") for line in following[1:]),
            "Unreleased section must contain a standalone subsection heading",
        )
        self.assertFalse(
            any(r"\\n" in line for line in lines[heading_index : heading_index + 20]),
            "Unreleased section contains literal \\n escape sequences instead of real newlines",
        )


if __name__ == "__main__":
    unittest.main()
