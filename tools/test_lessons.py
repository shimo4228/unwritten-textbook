import importlib.util
import tempfile
import unittest
from pathlib import Path

# 作業ツリーの頭に lessons/ のフォルダがあるので、名前でなくファイルの道から読む
_spec = importlib.util.spec_from_file_location("lessons_tool", Path(__file__).resolve().parent / "lessons.py")
lessons = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lessons)

PLAN = """---
made: 2026-12-11
---

# X-01 教案

## 位置

芯の一文

## 下書き

この下が全文。

# テーマ　第1回　題

## 復習

1. 前回の問い

## 本文

### 節

説明の文。

（図 fig1）

**小問1**　問いの文

## テーマをまたぐ一問

またぐ問い

## 今日の引っかかり

開いた問い

## 答え合わせ

小問1について。答えの文

（図 core）

## 参考文献

- 本
"""


class BlindTest(unittest.TestCase):
    def test_drops_answers_and_names_figures(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plan = root / "prep" / "X-01.md"
            (root / "prep" / "X-01").mkdir(parents=True)
            plan.write_text(PLAN, encoding="utf-8")
            (root / "prep" / "X-01" / "fig1.png").write_bytes(b"")
            (root / "prep" / "X-01" / "core.png").write_bytes(b"")
            small, cross = lessons.blind(plan, root / "out")
            sheet = (root / "out" / "sheet.md").read_text(encoding="utf-8")
        self.assertEqual((small, cross), (1, True))
        self.assertTrue(sheet.startswith("# テーマ　第1回　題"))
        self.assertIn("**小問1**　問いの文", sheet)
        self.assertIn("またぐ問い", sheet)
        self.assertIn("fig1.png）", sheet)
        for hidden in ("答えの文", "開いた問い", "- 本", "core", "芯の一文"):
            self.assertNotIn(hidden, sheet)


if __name__ == "__main__":
    unittest.main()
