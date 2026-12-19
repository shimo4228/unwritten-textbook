#!/usr/bin/env python3
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import settings  # noqa: E402


class TimezoneTest(unittest.TestCase):
    def write(self, text: str) -> Path:
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        p = Path(d.name) / "profile.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_default_without_file_or_line(self) -> None:
        self.assertEqual(settings.tz_name(Path("/nonexistent/profile.md")), "Asia/Tokyo")
        self.assertEqual(settings.tz_name(self.write("# 学習者の設定\n\n- 名前　A\n")), "Asia/Tokyo")

    def test_reads_line(self) -> None:
        self.assertEqual(settings.tz_name(self.write("## 学習者\n\n- 名前　A\n- 時間帯　Europe/Berlin\n")), "Europe/Berlin")

    def test_bad_name_stops(self) -> None:
        with self.assertRaises(SystemExit):
            settings.tz_name(self.write("- 時間帯　Nowhere/City\n"))

    def test_today_is_a_date(self) -> None:
        self.assertRegex(settings.today(self.write("- 時間帯　Pacific/Auckland\n")).isoformat(), r"^\d{4}-\d\d-\d\d$")


if __name__ == "__main__":
    unittest.main()
