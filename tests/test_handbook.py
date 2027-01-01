"""Rendering checks for the portable project handbook."""
import unittest

from scripts.build_handbook import inline, markdown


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


if __name__ == "__main__":
    unittest.main()
