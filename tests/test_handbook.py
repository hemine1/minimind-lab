"""Rendering checks for the portable project handbook."""
import unittest
from pathlib import Path
import tempfile
from unittest.mock import patch

from scripts import build_handbook
from scripts.build_handbook import chapter_paths, inline, markdown


class HandbookTests(unittest.TestCase):
    def test_html_is_escaped(self):
        self.assertEqual(inline("<script>bad</script>"), "&lt;script&gt;bad&lt;/script&gt;")

    def test_unsafe_link_is_discarded(self):
        self.assertEqual(inline("[unsafe](javascript:alert)"), "unsafe")

    def test_escaped_angle_link(self):
        self.assertEqual(inline("[report](<../experiments/report.html>)"), '<a href="../experiments/report.html">report</a>')

    def test_result_image_is_embedded(self):
        rendered = inline("![accuracy](../experiments/local-3060-v1/accuracy.svg)")
        self.assertIn('alt="accuracy"', rendered)
        self.assertIn("data:image/svg+xml;base64,", rendered)

    def test_external_image_is_not_fetched(self):
        self.assertEqual(inline("![remote](https://example.com/image.png)"), "remote")

    def test_table_and_code(self):
        rendered = markdown("| Name | Value |\n| --- | --- |\n| A | 1 |\n\n```python\nx < 2\n```")
        self.assertIn("<th>Name</th>", rendered)
        self.assertIn("<td>1</td>", rendered)
        self.assertIn("x &lt; 2", rendered)

    def test_chapters_after_nine_are_discovered_in_numeric_order(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for name in ("100-later.md", "09-nine.md", "10-ten.md",
                         "01-one.md", "README.md", "1-ignore.md"):
                (root / name).write_text("# Chapter\n", encoding="utf-8")
            self.assertEqual([path.name for path in chapter_paths(root)],
                             ["01-one.md", "09-nine.md", "10-ten.md", "100-later.md"])

    def test_generated_handbook_includes_later_chapter_and_rewrites_link(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            (root / "docs/09-nine.md").write_text(
                "# Nine\n\n[Ten](10-ten.md)\n", encoding="utf-8")
            (root / "docs/10-ten.md").write_text("# Ten\n\nLater chapter.\n", encoding="utf-8")
            with patch.object(build_handbook, "ROOT", root):
                build_handbook.main()
            html = (root / "docs/handbook.html").read_text(encoding="utf-8")
            self.assertIn('id="10-ten"', html)
            self.assertIn('href="#10-ten"', html)
            self.assertIn("Later chapter.", html)


if __name__ == "__main__":
    unittest.main()
