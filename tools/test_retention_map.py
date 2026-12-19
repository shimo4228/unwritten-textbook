"""tools/retention_map.py の見分けを確かめる。python3 -m unittest tools/test_retention_map.py"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import retention_map as rm  # noqa: E402


def ev(d: str, r: str, c: str = "X-01 概念", **kw: str) -> dict:
    return {"d": d, "c": c, "r": r, **kw}


class ClassifyTest(unittest.TestCase):
    def kind(self, *events: dict, name: str = "X-01 概念") -> str:
        return rm.classify(list(events), "X")[0][name].kind

    def test_only_due_event_is_unrated(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "due", until="2026-12-01")), "unrated")

    def test_first_pass_grows(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "good")), "grew")

    def test_on_time_pass_grows(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "good"), ev("2026-11-03", "good")), "grew")

    def test_two_days_of_again_is_stuck(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "again"), ev("2026-11-02", "again")), "stuck")

    def test_one_again_is_plain(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "good"), ev("2026-11-03", "again")), "plain")

    def test_same_day_pass_after_miss_does_not_end_streak(self) -> None:
        self.assertEqual(
            self.kind(ev("2026-11-01", "again"), ev("2026-11-02", "again"), ev("2026-11-02", "good")), "stuck"
        )

    def test_pass_after_many_misses_is_recovered_or_grew(self) -> None:
        events = [ev(f"2026-11-{d:02d}", "again") for d in range(1, 8)] + [ev("2026-11-08", "good")]
        states, latest = rm.classify(events, "X")
        s = states["X-01 概念"]
        before = rm.recall.replay(events[:-1])["X-01 概念"]
        grew = s.interval > (before.due - before.last_day).days
        self.assertEqual(s.kind, "grew" if grew else "recovered")

    def test_hard_the_day_after_again_is_recovered(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "again"), ev("2026-11-02", "hard")), "recovered")

    def test_older_pass_is_plain_when_another_concept_is_newer(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "good"), ev("2026-11-05", "good", c="X-02 別")), "plain")

    def test_other_theme_does_not_move_latest_day(self) -> None:
        self.assertEqual(self.kind(ev("2026-11-01", "good"), ev("2026-11-05", "good", c="Y-01 よそ")), "grew")


class ChainsTest(unittest.TestCase):
    KNOWN = {"X-01 a", "X-02 b"}

    def test_valid(self) -> None:
        chains = {"X": [{"nodes": [["a", "X-01 a"]]}, {"from": "a", "nodes": [["b", "X-02 b"]]}]}
        self.assertEqual(rm.check_chains(chains, self.KNOWN), [])

    def test_unknown_concept_and_unknown_from(self) -> None:
        chains = {"X": [{"nodes": [["a", "X-01 a"]]}, {"from": "z", "nodes": [["c", "X-09 無い"]]}]}
        self.assertEqual(len(rm.check_chains(chains, self.KNOWN)), 2)

    def test_three_columns_rejected(self) -> None:
        col = {"nodes": [["a", "X-01 a"]]}
        self.assertTrue(rm.check_chains({"X": [col, col, col]}, self.KNOWN))


class DrawTest(unittest.TestCase):
    def test_same_input_same_svg_and_three_colours_only(self) -> None:
        import re

        events = [ev("2026-11-01", "good"), ev("2026-11-01", "again", c="X-02 別"), ev("2026-11-02", "again", c="X-02 別")]
        states, latest = rm.classify(events, "X")
        a = rm.draw("X", states, latest, [], {})
        self.assertEqual(a, rm.draw("X", states, latest, [], {}))
        self.assertLessEqual(set(re.findall(r"#[0-9A-Fa-f]{6}", a)), {rm.PAPER, rm.INK, rm.ACCENT})


if __name__ == "__main__":
    unittest.main()
