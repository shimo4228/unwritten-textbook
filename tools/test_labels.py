"""見出しと印の表（tools/labels.json と learner/labels.json）のテスト。"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import labels  # noqa: E402
import lessons  # noqa: E402
import questions  # noqa: E402


def table(tmp: str, **groups: dict[str, str]) -> Path:
    path = Path(tmp) / "labels.json"
    path.write_text(json.dumps({"language": "Kiswahili", **groups}, ensure_ascii=False), encoding="utf-8")
    return path


class EngineTable(unittest.TestCase):
    def test_every_key_has_both_columns(self):
        for group, entries in labels.engine().items():
            for key, entry in entries.items():
                self.assertTrue(entry.get("ja"), f"{group}.{key}")
                self.assertTrue(entry.get("en"), f"{group}.{key}")

    def test_japanese_column_keeps_the_forms_the_rules_quote(self):
        # 日本語で学ぶ人の挙動を変えないための固定。変えるときは決まりの文と一緒に変える。
        fixed = {
            ("delivered", "answer_check"): "答え合わせ",
            ("delivered", "next_question"): "次の問題",
            ("delivered", "snag"): "今日の引っかかり",
            ("delivered", "references"): "参考文献",
            ("delivered", "correct"): "正解です",
            ("delivered", "miss"): "外れです",
            ("note", "concept_table"): "概念表",
            ("note", "review_questions"): "復習用の問い",
            ("note", "open_questions"): "開いたままの問い",
            ("curriculum", "on_hold"): "待ち",
            ("curriculum", "theme_handling"): "テーマの扱い",
            ("profile", "time_zone"): "時間帯",
            ("profile", "language"): "届ける言語",
            ("map", "title"): "定着の地図",
        }
        for (group, key), form in fixed.items():
            self.assertEqual(labels.engine()[group][key]["ja"], form)


class LearnerTable(unittest.TestCase):
    def test_without_a_learner_table_the_japanese_form_is_written(self):
        missing = Path("/nonexistent/labels.json")
        self.assertEqual(labels.label("delivered", "answer_check", missing), "答え合わせ")

    def test_learner_form_is_written_and_all_forms_are_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = table(tmp, delivered={"answer_check": "Majibu"})
            self.assertEqual(labels.label("delivered", "answer_check", path), "Majibu")
            self.assertEqual(labels.forms("delivered", "answer_check", path), ("Majibu", "答え合わせ", "Answer check"))
            # 表に無い鍵は日本語の形に落ちる
            self.assertEqual(labels.label("delivered", "references", path), "参考文献")

    def test_check_names_missing_and_unknown_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            full = labels.initial("en")
            del full["note"]["concept_table"]
            full["note"]["no_such_key"] = "x"
            path = Path(tmp) / "labels.json"
            path.write_text(json.dumps(full), encoding="utf-8")
            self.assertEqual(labels.check(path), ["missing　note.concept_table", "unknown　note.no_such_key"])

    def test_initial_tables_pass_the_check(self):
        for column in ("ja", "en"):
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "labels.json"
                path.write_text(json.dumps(labels.initial(column), ensure_ascii=False), encoding="utf-8")
                self.assertEqual(labels.check(path), [])


class ToolsReadOtherLanguages(unittest.TestCase):
    def test_answers_are_stripped_under_japanese_and_english_headings(self):
        for heading in ("答え合わせ", "Answer check"):
            draft = ["## 節1", "本文", "", f"## {heading}", "答えは3"]
            self.assertEqual(lessons.strip_answers(draft), ["## 節1", "本文"])

    def test_note_sections_are_found_under_japanese_and_english_headings(self):
        for heading in ("概念表", labels.engine()["note"]["concept_table"]["en"]):
            note = f"## 本編の要点\n\n- a\n\n## {heading}\n\n| x | y | z |\n\n## 開いたままの問い\n"
            self.assertIn("| x | y | z |", questions.note_section(note, "concept_table"))

    def test_theme_handling_lines_are_read_in_japanese_and_english(self):
        with tempfile.TemporaryDirectory() as tmp:
            for line in ("- 読む形のテーマ　G", "- Reading-form theme: G"):
                path = Path(tmp) / "CURRICULUM.md"
                path.write_text(f"## テーマの扱い\n\n{line}\n", encoding="utf-8")
                self.assertEqual(questions.themes_of_key("reading_form_theme", path), ("G",), line)


if __name__ == "__main__":
    unittest.main()
