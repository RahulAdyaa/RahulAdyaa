from unittest import TestCase
from xml.etree import ElementTree

from highlights import render


def row(n, state="Merged"):
    return dict(
        repo="test/sample",
        url=f"https://github.com/test/sample/pull/{n}",
        number=n,
        state=state,
        title=f"Change {n}",
        date=f"2026-12-{n:02d}",
    )


class HighlightTests(TestCase):
    def test_merged_and_open_lists_move_together(self):
        before, first_svg = render([row(1), row(2, "Open"), row(3, "Draft"), row(4, "Closed")])
        self.assertIn("2 open pull requests", before)
        self.assertIn("4 pull requests, 1 merged, 2 open, 1 project", first_svg)
        self.assertNotIn("Change 4", before)
        after, second_svg = render([row(1), row(2), row(3, "Draft"), row(4, "Closed")])
        self.assertIn("Change 2", after)
        self.assertIn("1 open pull request", after)
        self.assertNotIn("[#2]", after)
        self.assertIn("2 merged", second_svg)
        ElementTree.fromstring(second_svg)

    def test_latest_merges_use_title_without_editorial_note(self):
        text, svg = render([row(n) for n in range(1, 7)])
        self.assertNotIn("Change 2", text)
        self.assertLess(text.index("Change 6"), text.index("Change 3"))
        self.assertIn("6 merged", svg)
