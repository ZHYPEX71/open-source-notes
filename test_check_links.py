import tempfile
import unittest
from pathlib import Path

from check_links import check


class LinkCheckerTests(unittest.TestCase):
    def test_local_links_and_duplicate_headings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "guide.md").write_text("# Start\n# Start\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[good](guide.md#start-1) [bad](guide.md#missing) "
                "[absent](missing.md) [web](https://example.com)\n"
                "```md\n[ignored](not-there.md)\n```\n", encoding="utf-8"
            )
            problems, count = check(root)
            self.assertEqual(count, 2)
            self.assertEqual(len(problems), 2)
            self.assertTrue(any("missing heading" in item for item in problems))
            self.assertTrue(any("missing file" in item for item in problems))

    def test_exclude_generated_documentation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "generated").mkdir()
            (root / "generated" / "index.md").write_text("[built](index.html)\n", encoding="utf-8")
            (root / "README.md").write_text("# Home\n", encoding="utf-8")
            problems, count = check(root, ["generated/**"])
            self.assertEqual((problems, count), ([], 1))


if __name__ == "__main__":
    unittest.main()
