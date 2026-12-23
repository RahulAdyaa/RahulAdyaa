from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import activity as a

TIME = "2026-11-30T20:00:00Z"
URL = "https://github.com/org/lib/pull/7"


def event(kind, **payload):
    return dict(
        type=kind,
        payload=payload,
        public=True,
        id="100",
        created_at=TIME,
        actor={"login": a.USER},
        repo={"name": "org/lib"},
    )


def pr(number=7, state="open", user="org"):
    repo = f"https://github.com/{user}/lib"
    return dict(
        html_url=f"{repo}/pull/{number}",
        number=number,
        repository_url=repo,
        user={"login": a.USER},
        created_at="2026-11-10T10:00:00Z",
        title="Keep values",
        state="open" if state == "open" else "closed",
        pull_request={"merged_at": TIME if state == "merged" else None},
        closed_at=None if state == "open" else TIME,
    )


class ActivityTests(unittest.TestCase):
    def test_titles_stay_in_log_only(self):
        record = a.Entry(TIME, "100", "Opened", URL, "Keep values")
        block = a.summary([record], {})
        self.assertIn(f"1 Dec</sub> &nbsp; Opened [lib #7]({URL})", block)
        self.assertNotIn(record.title, block)
        self.assertIn(record.title, a.month_log("2026-12", [record]))

    def test_small_actions_update_month_link_without_displacing_code(self):
        push = event("PushEvent", head="f" * 40)
        star = event("WatchEvent") | {"id": "101"}
        records = a.timeline([push, star, star], {})
        block = a.summary(records, {})
        self.assertIn("December 2026 activity · 2 events](activity/2026-12.md)", block)
        self.assertIn("Pushed to", block)
        self.assertNotIn("Starred", block)
        self.assertIn("Starred", a.month_log("2026-12", records))

    def test_privacy(self):
        for override in (
            {"public": False},
            {"actor": {"login": "other"}},
            {"repo": {"name": a.PROFILE}},
        ):
            self.assertIsNone(a.event_entry(event("WatchEvent") | override, {}))

    def test_comment_without_body_or_untrusted_markup(self):
        e = event(
            "IssueCommentEvent",
            issue=dict(number=7, pull_request={}, title="x | y <img>\n[click](file)"),
            comment=dict(id=43, body="don't publish this"),
        )
        record = a.event_entry(e, {})
        self.assertEqual(record.url, URL + "#issuecomment-43")
        self.assertIn("org/lib #7", record.link())
        self.assertIn(r"\|", record.title)
        for raw in ("<img>", "[click]", "don't publish", "\n"):
            self.assertNotIn(raw, record.title)

    def test_ticket_prefix_is_removed_from_titles(self):
        self.assertEqual(a.clean("GH-3289: Test the CLI"), "Test the CLI")

    def test_review(self):
        e = event("PullRequestReviewEvent", pull_request={"number": 7}, review={"id": 123})
        self.assertEqual(a.event_entry(e, {}).url, URL + "#pullrequestreview-123")

    def test_push_links_to_range_without_branch_name(self):
        e = event("PushEvent", head="b" * 40, before="a" * 40, ref="refs/heads/example")
        record = a.event_entry(e, {})
        self.assertIn("/compare/", record.url)
        self.assertNotIn("example", record.link())
        self.assertIn("bbbbbbb", record.link())

    def test_merge_backfilled_and_deduplicated(self):
        prs = {URL: pr(state="merged")}
        for events in ([], [event("PullRequestEvent", number=7, action="merged")]):
            items = a.timeline(events, prs)
            self.assertCountEqual([i.action for i in items], ["Opened", "Merged"])
            self.assertIn("1 merged", a.summary(items, prs))

    def test_personal_pr_appears_without_inflating_counts(self):
        own = pr(user=a.USER, state="merged")
        prs = {own["html_url"]: own}
        items = a.timeline([], prs)
        self.assertCountEqual([i.action for i in items], ["Opened", "Merged"])
        self.assertIn("0 merged", a.summary(items, prs))

    def test_closure_and_draft(self):
        e = event("PullRequestEvent", number=7, action="closed")
        e["created_at"] = "2026-11-30T19:57:00Z"
        items = a.timeline([e], {URL: pr(state="closed")})
        self.assertEqual([i.at for i in items if i.action == "Closed"], [TIME])
        self.assertIn("Draft", a.index([], {URL: pr() | {"draft": True}}))

    def test_bad_markers(self):
        for text in ("", a.END + a.START, a.START + a.START + a.END):
            with self.assertRaises(ValueError):
                a.profile(text, "content")

    def test_idempotence_history_and_local_dates(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            readme = root / "README.md"
            readme.write_text(
                f"mine, on {a.MERGED_START}old{a.MERGED_END}.\n<!-- upstream:start -->\n<!-- upstream:end -->\n{a.START}\n{a.END}\nkeep me"
            )
            e = event("PushEvent", head="f" * 40)
            a.update(root, [e, e], {URL: pr()})
            files = {p: p.read_text() for p in root.rglob("*") if p.is_file()}
            self.assertTrue(files[readme].startswith("mine"))
            self.assertTrue(files[readme].endswith("keep me"))
            self.assertIn(f"mine, on {a.MERGED_START}old{a.MERGED_END}.", files[readme])
            log = files[root / "activity/2026-12.md"]
            self.assertIn("1 December", log)
            self.assertEqual(log.count("Pushed"), 1)
            a.update(root, [], {URL: pr()})
            self.assertEqual(files, {p: p.read_text() for p in root.rglob("*") if p.is_file()})
            a.update(root, [], {URL: pr(state="merged")})
            self.assertIn(f"mine, on {a.MERGED_START}[lib]({URL}){a.MERGED_END}.", readme.read_text())
            self.assertIn("1&nbsp;Dec&nbsp;2026", readme.read_text())
            plain = readme.read_text().replace(a.MERGED_START, "").replace(a.MERGED_END, "")
            readme.write_text(plain)
            a.update(root, [], {URL: pr(state="merged")})
            self.assertEqual(readme.read_text(), plain)

    @patch("activity.pages")
    def test_incomplete_search_never_replaces_data(self, pages):
        for incomplete in (True, False):
            pages.return_value = [dict(incomplete_results=incomplete, total_count=2, items=[pr()])]
            with self.assertRaises(RuntimeError):
                a.public_prs()

    @patch("activity.pages")
    def test_search_cap_with_boundary_overlap(self, pages):
        pages.side_effect = [
            [dict(incomplete_results=False, total_count=1001, items=[pr(n) for n in range(1, 1001)])],
            [dict(incomplete_results=False, total_count=2, items=[pr(1000), pr(1001)])],
        ]
        self.assertEqual(len(a.public_prs()), 1001)
        self.assertIn("created%3A%3C%3D", pages.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
