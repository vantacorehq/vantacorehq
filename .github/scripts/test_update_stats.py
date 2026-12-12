"""Offline tests for the VantaCore profile statistics generator."""
from __future__ import annotations

import io
import unittest
import urllib.error
from email.message import Message
from datetime import datetime, timezone
from collections import Counter
from unittest.mock import patch
from xml.etree import ElementTree

import update_stats


class StatisticsTests(unittest.TestCase):
    @patch.object(update_stats.time, "sleep")
    @patch.object(update_stats.urllib.request, "urlopen")
    def test_get_json_retries_transient_server_error(self, urlopen, sleep) -> None:
        failure = urllib.error.HTTPError(
            "https://api.github.com/test", 503, "unavailable", Message(), None
        )
        urlopen.side_effect = [failure, io.BytesIO(b'{"ok": true}')]

        self.assertEqual(
            update_stats.get_json("https://api.github.com/test"),
            {"ok": True},
        )
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once_with(1)

    @patch.object(update_stats.time, "sleep")
    @patch.object(update_stats.urllib.request, "urlopen")
    def test_get_json_honors_rate_limit_retry_after(self, urlopen, sleep) -> None:
        headers = Message()
        headers["Retry-After"] = "3"
        headers["X-RateLimit-Remaining"] = "0"
        failure = urllib.error.HTTPError(
            "https://api.github.com/test", 429, "rate limited", headers, None
        )
        urlopen.side_effect = [failure, io.BytesIO(b'{"items": [1, 2]}')]

        self.assertEqual(
            update_stats.get_json("https://api.github.com/test"),
            {"items": [1, 2]},
        )
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once_with(3)

    def test_rate_limit_delay_accepts_delta_seconds(self) -> None:
        now = datetime(2026, 12, 10, tzinfo=timezone.utc)
        self.assertEqual(
            update_stats.rate_limit_delay({"Retry-After": "12"}, 2, now),
            12,
        )

    def test_rate_limit_delay_accepts_http_date(self) -> None:
        now = datetime(2026, 12, 10, tzinfo=timezone.utc)
        self.assertEqual(
            update_stats.rate_limit_delay(
                {"Retry-After": "Thu, 10 Dec 2026 00:00:18 GMT"},
                1,
                now,
            ),
            18,
        )

    def test_rate_limit_delay_falls_back_for_invalid_headers(self) -> None:
        now = datetime(2026, 12, 10, tzinfo=timezone.utc)
        self.assertEqual(
            update_stats.rate_limit_delay(
                {"Retry-After": "not-a-date", "X-RateLimit-Reset": "invalid"},
                3,
                now,
            ),
            8,
        )

    def test_rendered_svg_is_valid_and_reports_portfolio_totals(self) -> None:
        svg = update_stats.render_svg(
            15,
            3,
            Counter({"Rust": 700, "Python": 300, "C++ & C": 100}),
        )
        root = ElementTree.fromstring(svg)
        namespace = "{http://www.w3.org/2000/svg}"

        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.find(f"{namespace}title").text, "VantaCore public portfolio statistics")
        text_nodes = [node.text or "" for node in root.iter(f"{namespace}text")]
        self.assertIn("15", text_nodes)
        self.assertIn("3", text_nodes)
        self.assertIn("C++ & C", text_nodes)
        self.assertIn("Rust", text_nodes)

        language_segments = [
            node for node in root.findall(f"{namespace}rect")
            if node.get("y") == "112" and node.get("height") == "12"
            and node.get("fill") != "#242a32"
        ]
        self.assertEqual(len(language_segments), 3)
        self.assertAlmostEqual(
            sum(float(node.get("width")) for node in language_segments),
            664.0,
            places=2,
        )

    def test_language_distribution_groups_small_languages_into_other(self) -> None:
        languages = Counter({f"Language {index}": 1000 - index for index in range(12)})
        svg = update_stats.render_svg(12, 4, languages)
        root = ElementTree.fromstring(svg)
        namespace = "{http://www.w3.org/2000/svg}"
        text_nodes = [node.text or "" for node in root.iter(f"{namespace}text")]
        self.assertIn("Other", text_nodes)
        segments = [
            node for node in root.findall(f"{namespace}rect")
            if node.get("y") == "112" and node.get("height") == "12"
            and node.get("fill") != "#242a32"
        ]
        self.assertAlmostEqual(sum(float(node.get("width")) for node in segments), 664.0, places=2)

    def test_empty_language_data_still_produces_valid_svg(self) -> None:
        svg = update_stats.render_svg(0, 0, Counter())
        root = ElementTree.fromstring(svg)
        text_nodes = [node.text or "" for node in root.iter() if node.tag.endswith("text")]
        self.assertIn("No language data available for this portfolio.", text_nodes)

    @patch.object(update_stats, "get_json")
    def test_collect_statistics_sums_languages_and_stars(self, get_json) -> None:
        get_json.side_effect = [
            {"Rust": 1200, "Python": 300},
            {"Rust": 800, "C": 500},
        ]
        repositories = [
            {"full_name": "vantacorehq/one", "stargazers_count": 2, "languages_url": "https://api.test/one"},
            {"full_name": "vantacorehq/two", "stargazers_count": 4, "languages_url": "https://api.test/two"},
        ]

        languages, stars = update_stats.collect_statistics(repositories)

        self.assertEqual(stars, 6)
        self.assertEqual(languages, Counter({"Rust": 2000, "Python": 300, "C": 500}))
        self.assertEqual(get_json.call_count, 2)

    @patch.object(update_stats, "get_json")
    def test_repository_listing_filters_forks_and_archives(self, get_json) -> None:
        get_json.side_effect = [
            [
                {"name": "active", "fork": False, "archived": False},
                {"name": "forked", "fork": True, "archived": False},
                {"name": "archived", "fork": False, "archived": True},
            ],
            [],
        ]

        repositories = update_stats.fetch_repositories()

        self.assertEqual([repo["name"] for repo in repositories], ["active"])
        self.assertEqual(get_json.call_count, 2)
        self.assertIn("page=1", get_json.call_args_list[0].args[0])
        self.assertIn("page=2", get_json.call_args_list[1].args[0])


if __name__ == "__main__":
    unittest.main()
