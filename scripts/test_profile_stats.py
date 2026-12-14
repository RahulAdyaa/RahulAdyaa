from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

import contributions as c
import profile_stats as stats


def calendar(start=date(2025, 12, 14), size=367):
    days = []
    for i in range(size):
        count = {0: 1, 1: 4, 2: 3, size - 1: 2}.get(i, 0)
        days.append({
            "date": (start + timedelta(days=i)).isoformat(),
            "contributionCount": count,
            "contributionLevel": c.LEVELS[count],
        })
    return {
        "totalContributions": 10,
        "weeks": [{"contributionDays": days[i:i + 7]} for i in range(0, len(days), 7)],
    }


class CalendarTests(TestCase):
    def test_counts_levels_and_sunday_grid(self):
        alt, svg = c.render(calendar())
        self.assertIn("Contributions 10, Active days 4", alt)
        self.assertIn("Current streak 1 day, Longest streak 3 days", alt)
        root = ElementTree.fromstring(svg)
        cells = [r for r in root.findall("{*}rect") if r.find("{*}title") is not None]
        self.assertEqual(len(cells), 367)
        self.assertEqual(cells[1].get("class"), "l4")
        self.assertEqual(cells[0].get("x"), cells[6].get("x"))
        self.assertEqual(cells[0].get("y"), cells[7].get("y"))
        self.assertIn(">Jan</text>", svg)
        self.assertIn(">Dec</text>", svg)

    def test_streaks_allow_an_unfinished_today(self):
        self.assertEqual(c.streaks([0, 0, 0]), (0, 0))
        self.assertEqual(c.streaks([3, 1, 0]), (2, 2))
        self.assertEqual(c.streaks([3, 1, 0, 0]), (0, 2))
        self.assertEqual(c.streaks([3, 1, 0, 2]), (1, 2))

    def test_includes_leap_day(self):
        alt, svg = c.render(calendar(date(2023, 12, 31), 366))
        self.assertIn("2024-02-29", svg)
        self.assertIn("30 Dec 2024", alt)

    def test_partial_or_inconsistent_data_rejected(self):
        data = calendar()
        data["totalContributions"] += 1
        with self.assertRaises(ValueError):
            c.render(data)
        data = calendar()
        data["weeks"][10]["contributionDays"].pop()
        with self.assertRaises(ValueError):
            c.render(data)
        with self.assertRaises(ValueError):
            c.render(calendar(size=30))

    @patch("profile_stats.query")
    def test_languages_include_only_public_projects_and_use_all_bytes(self, query):
        query.return_value = {
            "p0": {"visibility": "PUBLIC", "languages": {
                "totalSize": 200, "edges": [{"node": {"name": "Python"}, "size": 120}],
            }},
            "p1": {"visibility": "PRIVATE"},
        }
        with patch.dict(stats.PROJECTS, {"visible": "Public", "secret": "Hidden"}, clear=True):
            table = stats.languages()
        self.assertIn("Python&nbsp;60%", table)
        self.assertNotIn("secret", table)

    @patch("profile_stats.languages", return_value="Language table")
    @patch("profile_stats.query")
    def test_updates_are_stable_and_keep_the_last_good_snapshot(self, query, languages):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "activity").mkdir()
            readme = root / "README.md"
            readme.write_text("Header\n<!-- languages:start -->\n<!-- languages:end -->\n"
                              "<!-- calendar:start -->\n<!-- calendar:end -->\nFooter")
            query.return_value = {"contributionsCollection": {"contributionCalendar": calendar()}}
            stats.update(root)
            original = readme.read_text()
            svg = root / "activity/contributions.svg"
            image = svg.read_bytes()
            self.assertIn("activity/contributions.svg", original)
            self.assertIn("Language table", original)
            stats.update(root)
            self.assertEqual(readme.read_text(), original)
            query.return_value = {"contributionsCollection": None}
            languages.side_effect = ValueError()
            with patch("builtins.print") as log:
                stats.update(root)
            self.assertEqual(log.call_count, 2)
            self.assertEqual((readme.read_text(), svg.read_bytes()), (original, image))
