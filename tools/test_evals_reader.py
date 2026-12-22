"""tools/evals_reader.py の検査。python3 -m unittest tools/test_evals_reader.py"""

import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evals_reader as r  # noqa: E402

SAMPLE = r.roles.load(r.roles.ROOT / "examples" / "roles.md")

WORDS = """# 学習者が止まった言葉

| 使わない言葉 | 言い直す先 | 出どころ |
|---|---|---|
| 組の確率、組の驚き | 同時確率、同時確率の驚き | E-04 |
| 見込み（式の p を指して） | 確率 | B-13:68 |
| 床、続き方の割合（計算を指して） | エントロピーの計算 | B-11:47 |
"""

CASES = """# 材料

### d01
文書　lessons/E-04.md
出どころ　ためし
組　直す
外す行　組の確率
- 組の確率｜拾えるはず｜同時確率
- 山｜境目｜分布の形
"""


class ReaderTest(unittest.TestCase):
    def test_load_cases(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "cases.md"
            path.write_text(CASES, encoding="utf-8")
            (case,) = r.load_cases(path)
        self.assertEqual(case.doc, "lessons/E-04.md")
        self.assertEqual(case.drop, ["組の確率"])
        self.assertEqual([t[0] for t in case.targets], ["組の確率", "山"])

    def test_held_out_drops_only_the_named_rows(self):
        kept = r.held_out(WORDS, ["組の確率"])
        self.assertNotIn("組の確率", kept)
        self.assertIn("見込み", kept)
        self.assertIn("| 使わない言葉 |", kept)

    def test_listed_words_strips_notes(self):
        words = r.listed_words(WORDS)
        self.assertIn("見込み", words)
        self.assertIn("続き方の割合", words)
        self.assertNotIn("床", words)  # 一字の言葉は、ほかの語に当たるので数えない

    def test_score_separates_targets_listed_and_other(self):
        case = r.Case("d01", "lessons/E-04.md", "直す", ["組の確率"], [("組の確率", "拾えるはず", ""), ("山", "境目", "")])
        rows = r.parse_report(
            "12｜組の確率｜術語がある｜同時確率\n"
            "30｜同じ見込みで出る｜一覧にある｜確率\n"
            "44｜考え（q）｜呼び名｜近似分布\n"
            "50｜平らすぎます｜山が何を指すか分からない｜分布の形\n"
            "前置きの行\n"
        )
        text = r.score(case, rows, r.listed_words(WORDS))
        self.assertIn("- 組の確率（拾えるはず）　拾った", text)
        self.assertIn("- 山（境目）　要判定", text)
        self.assertIn("全部で 4。止まった言葉 2、一覧にある言葉 1、そのほか 1", text)

    def test_role_prompt_swaps_both_paths(self):
        # 公開の本体には learner/ が無いので、見本の値で型を埋める
        with mock.patch.object(r.roles, "load", lambda: SAMPLE):
            text = r.role_prompt(Path("/x/doc.md"), Path("/x/words.md"))
        self.assertIn("- /x/doc.md", text)
        self.assertIn("- /x/words.md", text)
        self.assertNotIn("- prep/words.md", text)


if __name__ == "__main__":
    unittest.main()
