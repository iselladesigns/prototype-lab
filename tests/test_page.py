import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "docs" / "index.html"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = Counter()
        self.ids = []
        self.meta = []
        self.external_assets = []
        self.steps = []
        self.references = []

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "meta":
            self.meta.append(attrs)
        for key in ("src", "href"):
            value = attrs.get(key, "")
            if value.startswith(("http:", "https:", "//", "javascript:")):
                self.external_assets.append(value)
        if "aria-labelledby" in attrs:
            self.references.extend(attrs["aria-labelledby"].split())
        if "data-step" in attrs:
            self.steps.append(attrs["data-step"])


class PrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = PageParser()
        cls.page.feed(PAGE.read_text(encoding="utf-8"))

    def test_document_structure(self):
        for tag in ("html", "head", "title", "main", "h1"):
            self.assertEqual(self.page.tags[tag], 1, tag)

    def test_responsive_viewport(self):
        self.assertTrue(any(
            item.get("name") == "viewport" and "width=device-width" in item.get("content", "")
            for item in self.page.meta
        ))

    def test_unique_and_valid_accessibility_ids(self):
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        self.assertTrue(set(self.page.references).issubset(self.page.ids))

    def test_demo_steps(self):
        self.assertEqual(self.page.steps, ["build", "review", "publish"])

    def test_no_external_assets(self):
        self.assertEqual(self.page.external_assets, [])


if __name__ == "__main__":
    unittest.main()
