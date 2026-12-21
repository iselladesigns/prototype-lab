import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AttributeChecks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.unsafe = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            value = (value or "").strip().lower()
            if name.startswith("on"):
                self.unsafe.append(f"{tag}: inline event attribute {name}")
            if name in {"href", "src", "action", "formaction"} and value.startswith(
                ("javascript:", "data:", "http:", "https:", "//")
            ):
                self.unsafe.append(f"{tag}: disallowed URL in {name}")


class SecurityChecks(unittest.TestCase):
    def test_page_has_no_inline_event_attributes_or_external_urls(self):
        parser = AttributeChecks()
        parser.feed((ROOT / "docs/index.html").read_text(encoding="utf-8"))
        self.assertEqual(parser.unsafe, [])

    def test_script_avoids_selected_unsafe_sinks(self):
        page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        for pattern in (r"\.innerHTML\s*=", r"\.outerHTML\s*=", r"\beval\s*\(",
                        r"\bdocument\.write\s*\(", r"\bnew\s+Function\s*\("):
            self.assertNotRegex(page, pattern)

    def test_workflow_uses_read_only_permissions_and_pinned_actions(self):
        workflow = (ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8")
        self.assertRegex(workflow, r"(?m)^permissions:\s*\n  contents: read\s*$")
        self.assertNotIn("pull_request_target", workflow)
        self.assertNotIn("self-hosted", workflow)
        actions = re.findall(r"(?m)^\s*uses:\s*([^\s#]+)", workflow)
        self.assertTrue(actions, "Expected at least one action")
        for action in actions:
            self.assertRegex(action, r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
