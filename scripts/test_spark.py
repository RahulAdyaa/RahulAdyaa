from datetime import date, timedelta
import unittest
from xml.etree import ElementTree

from spark import render


class ActivityChartTests(unittest.TestCase):
    def test_window_ends_on_latest_active_day(self):
        day = date(2026, 12, 14)
        days = {
            day: 3,
            day - timedelta(days=13): 100,
            day - timedelta(days=14): 999,
            day + timedelta(days=1): 0,
        }
        svg = render(days)
        self.assertEqual(svg, render(dict(reversed(list(days.items())))))
        root = ElementTree.fromstring(svg)
        labels = [node.text for node in root.findall(".//{*}text")]
        self.assertEqual(labels[:2], ["103 public events", "1 Dec – 14 Dec 2026"])
        self.assertIn("100", labels)
        self.assertNotIn("999", labels)
        self.assertEqual(len(root.findall(".//{*}rect")), 15)

    def test_year_rollover_and_singular(self):
        svg = render({date(2027, 1, 1): 1})
        self.assertIn("19 Dec 2026 – 1 Jan 2027", svg)
        self.assertIn(">1 public event<", svg)

    def test_no_data(self):
        svg = render({})
        ElementTree.fromstring(svg)
        self.assertIn("No public activity recorded", svg)
        self.assertEqual(svg, render({date(2026, 9, 20): 0}))
