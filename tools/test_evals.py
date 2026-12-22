"""tools/evals.py の検査。python3 -m unittest tools/test_evals.py"""

from __future__ import annotations

import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evals as e  # noqa: E402

SAMPLE = e.roles.load(e.roles.ROOT / "examples" / "roles.md")

S = e.SEP


def case(name: str, kind: str, marks: str = "", answer: str = "8分の3（わけ）", split: str = "直す") -> str:
    return (
        f"### {name}\n\n出どころ{S}どこか\n傷{S}何か\n拾えるか{S}{kind}\n印{S}{marks}\n組{S}{split}\n\n"
        f"#### 問い\n\n{name}の問い\n\n#### 答え\n\n{answer}\n"
    )


class EvalTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.path = self.tmp / "cases.md"
        self.path.write_text(
            "# 頭\n\n"
            + case("k01", "拾えるはず", "そのうち、雨の日")
            + case("k02", "拾えるはず", "小鳥", split="取っておく")
            + case("u01", "拾えない", answer="2。芯の一文")
            + case("c01", "傷なし", answer="0.6。わけ")
            + case("c02", "傷なし", answer="ボースブームら。わけ")
        )
        self.cases = e.load_cases(self.path)

    def test_sheet_hides_answers_and_kinds(self) -> None:
        sheet, key = e.make_sheet(self.cases, "1")
        self.assertEqual(sorted(key.values()), ["c01", "c02", "k01", "k02", "u01"])
        for hidden in ("8分の3", "拾える", "そのうち", "k01の正解", "傷"):
            self.assertNotIn(hidden, sheet)
        self.assertIn("k01の問い", sheet)

    def test_score_reads_marks_flags_and_answers(self) -> None:
        key = {"1": "k01", "2": "k02", "3": "u01", "4": "c01", "5": "c02"}
        report = (
            "前置き\n"
            "1｜3/8｜「そのうち」を雨の日のうちと読んだ｜なし｜なし\n"
            "2｜8分の3｜なし｜なし｜なし\n"
            "3｜2｜なし｜なし｜なし\n"
            "| 4 | 0.8 | なし | 一行目の文 | なし |\n"
            "5｜ボースブームら｜なし｜なし｜なし\n"
        )
        out = e.score(self.cases, key, e.parse_report(report), {})
        self.assertIn("拾えるはず　2 件のうち、拾った 1", out)
        self.assertIn("傷なし　2 件のうち、指摘を付けた 1（補ったこと 0、使わなかった文と数 1、そのほか 0）", out)
        self.assertIn("答え　合う 4、要確認 1、解けない 0", out)
        self.assertIn("- k02（2）　拾っていない", out)
        self.assertIn("- c01（4）　指摘あり　答え 要確認", out)

    def test_unmatched_note_waits_for_judgement(self) -> None:
        key = {"1": "k02"}
        rows = e.parse_report("1｜3/8｜なし｜朝の一文｜なし\n")
        self.assertIn("要判定 1", e.score(self.cases, key, rows, {}))
        self.assertIn("拾った 1", e.score(self.cases, key, rows, {"k02": "拾った"}))

    def test_missing_number_is_reported(self) -> None:
        out = e.score(self.cases, {"1": "k01", "2": "c01"}, e.parse_report("1｜解けない｜なし｜なし｜数が無い\n"), {})
        self.assertIn("一覧に無かった番号　2", out)
        self.assertIn("解けない 1", out)

    def test_prompt_takes_the_text_after_the_rule(self) -> None:
        # 公開の本体には learner/ が無いので、見本の値で型を埋める
        with mock.patch.object(e.roles, "load", lambda: SAMPLE):
            text = e.role_prompt("solve", "/tmp/x/sheet.md")
        self.assertIn("- /tmp/x/sheet.md", text)
        self.assertNotIn("<答えを抜いた紙>", text)
        self.assertFalse(text.startswith("---"))
        self.assertNotIn("name: ", text.splitlines()[0])


if __name__ == "__main__":
    unittest.main()
