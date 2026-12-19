"""tools/recall.py の読み直しの決まりを確かめる。python3 -m unittest tools/test_recall.py"""

import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recall  # noqa: E402


def ev(d: str, r: str, c: str = "X-01 概念", **kw: str) -> dict:
    return {"d": d, "c": c, "r": r, **kw}


class ReplayTest(unittest.TestCase):
    def due(self, *events: dict) -> date | None:
        return recall.replay(list(events))["X-01 概念"].due

    def test_first_good_comes_back_in_two_days(self) -> None:
        self.assertEqual(self.due(ev("2026-11-01", "good")), date(2026, 11, 3))

    def test_again_comes_back_next_day(self) -> None:
        self.assertEqual(self.due(ev("2026-11-01", "again")), date(2026, 11, 2))

    def test_same_day_pass_after_miss_stays_again(self) -> None:
        self.assertEqual(
            self.due(ev("2026-11-01", "again"), ev("2026-11-01", "good")),
            self.due(ev("2026-11-01", "again")),
        )

    def test_order_within_a_day_does_not_matter(self) -> None:
        self.assertEqual(
            self.due(ev("2026-11-01", "good"), ev("2026-11-01", "again")),
            self.due(ev("2026-11-01", "again"), ev("2026-11-01", "good")),
        )

    def test_due_event_places_date_without_rating(self) -> None:
        c = recall.replay([ev("2026-11-01", "due", until="2026-11-04")])["X-01 概念"]
        self.assertEqual((c.due, c.last_rating, c.lapses), (date(2026, 11, 4), None, 0))

    def test_rating_wins_over_due_event_on_same_day(self) -> None:
        self.assertEqual(
            self.due(ev("2026-11-01", "good"), ev("2026-11-01", "due", until="2026-11-02")),
            date(2026, 11, 3),
        )

    def test_hard_grows_slower_than_good(self) -> None:
        hard, good = self.due(ev("2026-11-01", "hard")), self.due(ev("2026-11-01", "good"))
        assert hard and good
        self.assertLess(hard, good)

    def test_rating_after_due_event_takes_over(self) -> None:
        self.assertEqual(
            self.due(ev("2026-11-01", "due", until="2026-11-20"), ev("2026-11-05", "good")),
            date(2026, 11, 7),
        )

    def test_late_pass_grows_longer_than_on_time_pass(self) -> None:
        on_time = self.due(ev("2026-11-01", "good"), ev("2026-11-03", "good"))
        late = self.due(ev("2026-11-01", "good"), ev("2026-11-10", "good"))
        assert on_time and late
        self.assertGreater(late - date(2026, 11, 10), on_time - date(2026, 11, 3))

    def test_lapses_count_days_not_events(self) -> None:
        c = recall.replay([ev("2026-11-01", "again"), ev("2026-11-01", "again"), ev("2026-11-02", "again")])
        self.assertEqual(c["X-01 概念"].lapses, 2)


class LoadTest(unittest.TestCase):
    def load(self, text: str) -> list[dict]:
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "recall.jsonl"
            p.write_text(text, encoding="utf-8")
            return recall.load_events(p)

    def test_reads_valid_lines_and_skips_blank(self) -> None:
        self.assertEqual(len(self.load('{"d": "2026-11-01", "c": "X", "r": "good"}\n\n')), 1)

    def test_stops_on_bad_lines(self) -> None:
        for bad in (
            "{broken",
            '{"d": "2026-11-01", "c": "X", "r": "pass"}',
            '{"d": "11/01", "c": "X", "r": "good"}',
            '{"d": "2026-11-01", "c": "X", "r": "due"}',
            '{"d": "2026-11-05", "c": "X", "r": "due", "until": "2026-11-01"}',
        ):
            with self.assertRaises(SystemExit, msg=bad):
                self.load(bad + "\n")


class HistoryTest(unittest.TestCase):
    def run_history(self, lines: list[str], names: list[str], last: int = 0) -> tuple[int, str]:
        import argparse
        import contextlib
        import io
        import tempfile
        from unittest import mock

        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "recall.jsonl"
            p.write_text("\n".join(lines) + "\n", encoding="utf-8")
            out = io.StringIO()
            with mock.patch.object(recall, "EVENTS", p), mock.patch.object(
                recall.load_events, "__defaults__", (p,)
            ), contextlib.redirect_stdout(out):
                rc = recall.cmd_history(argparse.Namespace(names=names, last=last))
            return rc, out.getvalue()

    LINES = [
        '{"d": "2026-11-01", "c": "X-01 概念", "r": "again", "src": "一つ目"}',
        '{"d": "2026-11-02", "c": "Y-01 別", "r": "good", "src": "よそ"}',
        '{"d": "2026-11-02", "c": "X-01 概念", "r": "due", "until": "2026-11-03", "src": "二つ目"}',
        '{"d": "2026-11-03", "c": "X-01 概念", "r": "good", "src": "三つ目"}',
    ]

    def test_lists_only_that_concept_in_order(self) -> None:
        rc, out = self.run_history(self.LINES, ["X-01 概念"])
        self.assertEqual(rc, 0)
        self.assertNotIn("よそ", out)
        self.assertLess(out.index("一つ目"), out.index("三つ目"))
        self.assertIn("due→2026-11-03", out)

    def test_last_keeps_newest_and_counts_older(self) -> None:
        _, out = self.run_history(self.LINES, ["X-01 概念"], last=1)
        self.assertNotIn("一つ目", out)
        self.assertIn("三つ目", out)
        self.assertIn("2 件", out)

    def test_unknown_name_fails(self) -> None:
        rc, out = self.run_history(self.LINES, ["X-01 概念", "Z-09 無い"])
        self.assertEqual(rc, 1)
        self.assertIn("記録に無い", out)


class WeakTest(unittest.TestCase):
    def run_weak(self, events: list[dict], days: int = 5, minimum: int = 3) -> str:
        import argparse
        import contextlib
        import io
        from unittest import mock

        out = io.StringIO()
        with mock.patch.object(recall, "load_events", lambda *a: events), contextlib.redirect_stdout(out):
            recall.cmd_weak(argparse.Namespace(days=days, min=minimum))
        return out.getvalue()

    def test_counts_again_days_not_streak(self) -> None:
        events = [ev(f"2026-11-0{i}", r) for i, r in enumerate(["again", "again", "hard", "again", "again"], 1)]
        self.assertIn("X-01 概念　again 4/5日", self.run_weak(events))

    def test_same_day_again_and_good_counts_as_again_day(self) -> None:
        events = [ev("2026-11-01", "again"), ev("2026-11-01", "good"), ev("2026-11-02", "again"), ev("2026-11-03", "again")]
        self.assertIn("again 3/3日", self.run_weak(events))

    def test_only_recent_days_and_due_ignored(self) -> None:
        events = [ev(f"2026-11-0{i}", "again") for i in range(1, 4)]
        events += [ev("2026-11-05", "due", until="2026-11-06")]
        events += [ev(f"2026-11-1{i}", "good") for i in range(0, 5)]
        self.assertNotIn("X-01", self.run_weak(events))

    def test_due_only_days_are_not_rating_days(self) -> None:
        events = [ev(f"2026-11-0{i}", "again") for i in range(1, 4)]
        events += [ev("2026-11-04", "due", until="2026-11-05"), ev("2026-11-05", "due", until="2026-11-06")]
        self.assertIn("again 3/3日", self.run_weak(events, days=3))

    def test_ties_newest_day_first_then_more_lapses(self) -> None:
        events = [ev("2026-11-01", "again", c="A-01 古い"), ev("2026-11-02", "again", c="A-01 古い")]
        events += [ev("2026-11-03", "again", c="B-01 新しい"), ev("2026-11-04", "again", c="B-01 新しい")]
        events += [ev("2026-10-01", "again", c="C-01 外れ多い"), ev("2026-11-03", "again", c="C-01 外れ多い"),
                   ev("2026-11-04", "again", c="C-01 外れ多い")]
        out = self.run_weak(events, days=2, minimum=2)
        self.assertLess(out.index("C-01 外れ多い"), out.index("B-01 新しい"))
        self.assertLess(out.index("B-01 新しい"), out.index("A-01 古い"))

    def test_weakness_mode_again_line_is_not_counted(self) -> None:
        events = [ev(f"2026-11-0{i}", "again") for i in range(1, 3)]
        events += [ev("2026-11-03", "again", src="弱点克服モード。全体の形まで通った"), ev("2026-11-03", "good")]
        events += [ev("2026-11-04", "good")]
        self.assertNotIn("X-01", self.run_weak(events))

    def test_more_again_days_come_first(self) -> None:
        events = [ev(f"2026-11-0{i}", "again", c="A-01 少ない") for i in range(1, 4)]
        events += [ev(f"2026-11-0{i}", "again", c="B-01 多い") for i in range(1, 5)]
        out = self.run_weak(events)
        self.assertLess(out.index("B-01 多い"), out.index("A-01 少ない"))


if __name__ == "__main__":
    unittest.main()
