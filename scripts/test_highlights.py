from unittest import TestCase
from xml.etree import ElementTree

from highlights import contributes_to, render


def row(n, state="Merged", repo="test/sample"):
    return dict(
        repo=repo,
        url=f"https://github.com/{repo}/pull/{n}",
        number=n,
        state=state,
        title=f"Change {n}",
        date=f"2026-12-{n:02d}",
        day=f"{n} Dec 2026",
    )


class HighlightTests(TestCase):
    def test_only_merged_changes_are_listed_while_counts_stay_current(self):
        before, first_svg = render([row(1), row(2, "Open"), row(3, "Draft"), row(4, "Closed")])
        self.assertNotIn("[#2]", before)
        self.assertNotIn("[#3]", before)
        self.assertIn("4 pull requests, 1 merged, 2 open, 1 project", first_svg)
        self.assertNotIn("Change 4", before)
        after, second_svg = render([row(1), row(2), row(3, "Draft"), row(4, "Closed")])
        self.assertIn("Change 2", after)
        self.assertIn("[#2]", after)
        self.assertNotIn("[#3]", after)
        self.assertIn("2 merged, 1 open", second_svg)
        ElementTree.fromstring(second_svg)

    def test_no_open_request_dropdown_or_outcomes_link(self):
        for rows in ([], [row(1, "Open")], [row(1), row(2, "Open"), row(3, "Draft")]):
            text, _ = render(rows)
            self.assertNotIn("<details>", text)
            self.assertNotIn("All pull requests and outcomes", text)
            self.assertIn("activity/upstream.svg", text)

    def test_groups_decisions_by_repository(self):
        text, _ = render([row(1), row(2), row(3, "Open"), row(4, "Closed")])
        self.assertEqual(text.count("| **sample** |"), 1)
        self.assertIn("2&nbsp;merged<br><sub>2&nbsp;Dec&nbsp;2026</sub><br>1&nbsp;open", text)
        self.assertIn("Change 1", text)
        self.assertIn("Change 2", text)
        self.assertNotIn("Change 4", text)

    def test_latest_merges_use_title_without_editorial_note(self):
        text, svg = render([row(n) for n in range(1, 7)])
        self.assertNotIn("Change 2", text)
        self.assertLess(text.index("Change 6"), text.index("Change 3"))
        self.assertIn("6 merged", svg)

    def test_older_changes_are_linked_when_a_row_is_full(self):
        text, _ = render([row(n) for n in range(1, 7)])
        search = "https://github.com/test/sample/pulls?q=is%3Apr+is%3Amerged+author%3ARahulAdyaa"
        self.assertIn(f"[2 more merged]({search})", text)
        text, _ = render([row(n) for n in range(1, 5)])
        self.assertNotIn("more merged", text)

    def test_no_merged_project_is_ever_dropped(self):
        rows = [row(n, repo=f"org/lib{n}") for n in range(1, 13)]
        text, _ = render(rows)
        self.assertEqual(text.count("| **lib"), 8)
        self.assertLess(text.index("**lib12**"), text.index("**lib5**"))
        self.assertIn("Also merged in ", text)
        for r in rows:
            self.assertIn(r["url"], text)
        self.assertNotIn("Also merged in", render(rows[:8])[0])

    def test_about_line_follows_merged_projects(self):
        self.assertEqual(contributes_to([row(1, "Open")]), "")
        one = [row(1, repo="qutip/qutip"), row(5, "Open", "org/new")]
        self.assertEqual(contributes_to(one), "[QuTiP](https://github.com/qutip/qutip/pull/1)")
        two = one + [row(2, repo="org/a"), row(3, repo="org/a")]
        self.assertEqual(
            contributes_to(two),
            "[a](https://github.com/org/a/pull/3) and [QuTiP](https://github.com/qutip/qutip/pull/1)",
        )
        text = contributes_to([row(n, repo=f"org/lib{n}") for n in range(1, 10)])
        self.assertTrue(text.endswith("[lib5](https://github.com/org/lib5/pull/5) and [4 more](#-open-source)"))

    def test_note_replaces_title_and_test_link_is_optional(self):
        text, _ = render([row(4031, repo="apache/parquet-java"), row(3138, repo="qutip/qutip")])
        self.assertNotIn("Change 4031", text)
        parquet = next(line for line in text.splitlines() if "parquet-java**" in line)
        self.assertNotIn("[test]", parquet)
        self.assertNotIn("None", text)
        self.assertEqual(text.count("[test]"), 1)
