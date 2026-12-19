"""tools/questions.py の検査。python3 -m unittest tools/test_questions.py"""

from __future__ import annotations

import sys
import tempfile
import unittest
from unittest import mock
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import questions as q  # noqa: E402

S = q.SEP


def section(name: str, written: str, form: str = "場面の形", body: str = "一", **meta: str) -> str:
    extra = "".join(f"{k}{S}{v}\n" for k, v in meta.items())
    return f"### {name}\n\n書いた日{S}{written}\n形{S}{form}\n{extra}\n#### 問い\n\n{body}\n\n#### 答え\n\n答\n"


def ev(d: str, c: str, r: str, src: str = "") -> dict:
    return {"d": d, "c": c, "r": r, "src": src}


def due_line(day: str, name: str) -> str:
    return f"- {day}{S}{name}{S}外れ0{S}前回 12/1 good\n"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.questions = self.tmp / "due-questions.md"
        self.due = self.tmp / "due.md"
        self.bank = q.Bank(self.tmp / "bank")

    def reload(self) -> q.Bank:
        return q.Bank(self.tmp / "bank")

    def fill(self, name: str, entries: list[tuple[str, str, str]]) -> None:
        """entries は（書いた日、形、出した日）。"""
        for written, form, asked in entries:
            self.bank.put(q.parse(section(name, written, form, body=written))[1][0], asked, "good", None)

    def plan(self, events: dict, names: list[str]) -> q.Plan:
        self.due.write_text("# 頭\n\n" + "".join(due_line("2026-12-06", n) for n in names))
        return q.pick(self.questions, self.due, self.bank, events, date(2026, 12, 5))


RM = "12/2 の復習モードの3"


class StashTest(Base):
    def test_asked_moves_and_unasked_stays(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01") + section("A-02 い", "2026-12-01"))
        events = {"A-01 あ": [ev("2026-12-02", "A-01 あ", "good", RM)], "A-02 い": [ev("2026-12-01", "A-02 い", "good", RM)]}
        moved = q.stash(self.questions, self.bank, events)
        self.assertEqual(len(moved), 1)
        bank = self.reload()
        self.assertEqual([s.name for s in bank.sections], ["A-01 あ"])
        self.assertEqual(bank.sections[0].all("出した日"), ["2026-12-02 good"])
        self.assertEqual([s.name for s in q.parse(self.questions.read_text())[1]], ["A-02 い"])

    def test_same_day_answer_after_build_counts(self) -> None:
        # 夜に置いた問いに、その夜のうち（同じ日付）に答えた分は、出来事の数で見分ける
        before = [ev("2026-12-05", "A-01 あ", "good", RM)]
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-05", 記録="1"))
        self.assertEqual(q.stash(self.questions, self.bank, {"A-01 あ": before}), [])
        after = before + [ev("2026-12-05", "A-01 あ", "again", "12/5 の夜の復習モードの1")]
        q.stash(self.questions, self.reload(), {"A-01 あ": after})
        self.assertEqual(self.reload().of("A-01 あ")[0].all("出した日"), ["2026-12-05 again"])

    def test_weakness_mode_event_is_not_asked(self) -> None:
        # 弱点克服モードの出来事は「復習モード」の語を持たないので、期日の問いは出ていない（出した日を付けずに移す）
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01", 記録="0"))
        events = {"A-01 あ": [ev("2026-12-02", "A-01 あ", "again", "弱点克服モード。一手の1で外れた")]}
        q.stash(self.questions, self.bank, events)
        self.assertEqual(self.reload().of("A-01 あ")[0].all("出した日"), [])

    def test_retry_part_survives_stash(self) -> None:
        body = "問いの文\n\n#### 答え\n\n答\n\n#### 外れたとき\n\n手当て\n\n#### 出し直し\n\n別の場面"
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01", body=body, 記録="0"))
        q.stash(self.questions, self.bank, {"A-01 あ": [ev("2026-12-02", "A-01 あ", "again", RM)]})
        self.assertIn("#### 出し直し\n\n別の場面", self.reload().of("A-01 あ")[0].body)

    def test_event_outside_review_mode_is_not_asked(self) -> None:
        # 朝の前置きや小問の出来事では、期日の問いは出ていない。出題の側の印も付けない
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01", 記録="0"))
        events = {"A-01 あ": [{"d": "2026-12-02", "c": "A-01 あ", "r": "due", "until": "2026-12-03", "src": "C-20 の復習1 出題の側で外れた"}]}
        q.stash(self.questions, self.bank, events)
        got = self.reload().of("A-01 あ")[0]
        self.assertEqual(got.all("出した日"), [])
        self.assertIsNone(got.get("使わない"))
        self.assertEqual(q.parse(self.questions.read_text())[1], [])

    def test_worst_rating_of_the_day_and_question_side_ban(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01") + section("A-02 い", "2026-12-01"))
        events = {
            "A-01 あ": [ev("2026-12-02", "A-01 あ", "good", RM), ev("2026-12-02", "A-01 あ", "again", RM)],
            "A-02 い": [{"d": "2026-12-02", "c": "A-02 い", "r": "due", "until": "2026-12-03", "src": RM + " 出題の側で外れた"}],
        }
        q.stash(self.questions, self.bank, events)
        bank = self.reload()
        self.assertEqual(bank.of("A-01 あ")[0].all("出した日"), ["2026-12-02 again"])
        self.assertEqual(bank.of("A-02 い")[0].all("出した日"), ["2026-12-02 due"])
        self.assertIsNotNone(bank.of("A-02 い")[0].get("使わない"))

    def test_reused_question_comes_back_to_the_same_entry(self) -> None:
        self.bank.put(q.parse(section("A-01 あ", "2026-11-20"))[1][0], "2026-11-21", "good", None)
        self.bank.save()
        events = {"A-01 あ": [ev("2026-11-21", "A-01 あ", "good", RM), ev("2026-12-03", "A-01 あ", "good", RM)]}
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-11-20", 置いた日="2026-12-04", 記録="2"))
        self.assertEqual(q.stash(self.questions, self.reload(), events), [])
        events["A-01 あ"].append(ev("2026-12-05", "A-01 あ", "good", RM))
        q.stash(self.questions, self.reload(), events)
        mine = self.reload().of("A-01 あ")
        self.assertEqual(len(mine), 1)
        self.assertEqual(mine[0].all("出した日"), ["2026-11-21 good", "2026-12-05 good"])
        self.assertIsNone(mine[0].get("置いた日"))
        self.assertIsNone(mine[0].get("記録"))

    def test_unreviewed_flag_survives_until_reviewed(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-11-20", 記録="0", 見直し="まだ") + section("A-02 い", "2026-11-20", 記録="0", 見直し="まだ"))
        q.stash(self.questions, self.bank, {"A-01 あ": [ev("2026-12-05", "A-01 あ", "good", RM)]})
        self.assertEqual(self.reload().of("A-01 あ")[0].get("見直し"), "まだ")
        self.assertEqual(q.reviewed(self.questions), 1)
        self.assertIsNone(q.parse(self.questions.read_text())[1][0].get("見直し"))


    def test_same_day_events_before_placing_do_not_count(self) -> None:
        # 朝に出題の側で外れ、その夜に置いた新しい問いが、夜のうちに何も示されずに通った
        morning = {"d": "2026-12-05", "c": "A-01 あ", "r": "due", "until": "2026-12-06", "src": RM + " 出題の側で外れた"}
        night = ev("2026-12-05", "A-01 あ", "good", "12/5 の夜の復習モードの1")
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-05", 記録="1"))
        q.stash(self.questions, self.bank, {"A-01 あ": [morning, night]})
        got = self.reload().of("A-01 あ")[0]
        self.assertEqual(got.all("出した日"), ["2026-12-05 good"])
        self.assertIsNone(got.get("使わない"))

    def test_mixed_wording_is_not_a_ban(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01", 記録="0"))
        q.stash(self.questions, self.bank, {"A-01 あ": [ev("2026-12-02", "A-01 あ", "again", RM + " 目盛りの断りは出題の側、見分けは理解の側")]})
        self.assertIsNone(self.reload().of("A-01 あ")[0].get("使わない"))


class PickTest(Base):
    def test_three_ways(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-04"))
        self.fill("A-02 い", [("2026-11-20", "名前の形", "2026-11-21"), ("2026-12-01", "場面の形", "2026-12-05")])
        events = {
            "A-02 い": [ev("2026-12-05", "A-02 い", "good")],
            "A-03 う": [ev("2026-12-05", "A-03 う", "good")],
        }
        plan = self.plan(events, ["A-01 あ", "A-02 い", "A-03 う"])
        self.assertEqual([s.name for s in plan.copy], ["A-01 あ"])
        self.assertEqual([(s.name, s.written) for s in plan.reuse], [("A-02 い", "2026-11-20")])
        self.assertEqual([n for n, _ in plan.write], ["A-03 う"])

    def test_due_after_the_day_after_is_not_a_target(self) -> None:
        self.due.write_text(due_line("2026-12-06", "A-01 あ") + due_line("2026-12-07", "A-02 い"))
        self.assertEqual(q.targets(self.due, date(2026, 12, 5)), ["A-01 あ"])

    def test_failed_concept_is_written(self) -> None:
        self.fill("A-02 い", [("2026-11-20", "場面の形", "2026-11-21"), ("2026-12-01", "場面の形", "2026-12-05")])
        for rating in ("again", "hard"):
            events = {"A-02 い": [ev("2026-12-05", "A-02 い", "good"), ev("2026-12-05", "A-02 い", rating)]}
            plan = self.plan(events, ["A-02 い"])
            self.assertEqual(plan.reuse, [])
            self.assertEqual([n for n, _ in plan.write], ["A-02 い"])

    def test_latest_question_is_not_reused(self) -> None:
        self.fill("A-02 い", [("2026-12-01", "場面の形", "2026-12-05")])
        events = {"A-02 い": [ev("2026-12-05", "A-02 い", "good")]}
        plan = self.plan(events, ["A-02 い"])
        self.assertEqual(plan.reuse, [])
        self.assertEqual([n for n, _ in plan.write], ["A-02 い"])

    def test_same_asked_day_takes_newer_written_as_latest(self) -> None:
        self.fill("A-02 い", [("2026-11-28", "名前の形", "2026-12-03"), ("2026-11-29", "場面の形", "2026-12-03")])
        events = {"A-02 い": [ev("2026-12-03", "A-02 い", "good")]}
        self.assertEqual(self.plan(events, ["A-02 い"]).reuse[0].written, "2026-11-28")
        self.assertEqual(self.bank.latest_asked("A-02 い").written, "2026-11-29")

    def test_never_asked_question_in_bank_is_usable(self) -> None:
        self.bank.put(q.parse(section("A-02 い", "2026-12-01"))[1][0], None, "", None)
        events = {"A-02 い": [ev("2026-12-05", "A-02 い", "good")]}
        self.assertEqual(self.plan(events, ["A-02 い"]).reuse[0].written, "2026-12-01")

    def test_banned_and_calculation_are_not_reused(self) -> None:
        self.fill("B-01 か", [("2026-11-20", "計算", "2026-11-21"), ("2026-11-25", "場面の形", "2026-11-26"),
                              ("2026-12-01", "場面の形", "2026-12-05")])
        self.bank.find("B-01 か", "2026-11-25").meta.append(("使わない", "出題の側で外れた"))
        events = {"B-01 か": [ev("2026-12-05", "B-01 か", "good")]}
        plan = self.plan(events, ["B-01 か"])
        self.assertEqual(plan.reuse, [])
        self.assertEqual(plan.write[0][1].written, "2026-11-20")  # 計算は、数を替える元として渡す

    def test_other_form_first_then_least_recent(self) -> None:
        self.fill("B-02 き", [("2026-11-10", "場面の形", "2026-11-11"), ("2026-11-20", "名前の形", "2026-11-25"),
                              ("2026-12-01", "場面の形（二つから選ぶ）", "2026-12-05")])
        events = {"B-02 き": [ev("2026-12-05", "B-02 き", "good")]}
        self.assertEqual(self.plan(events, ["B-02 き"]).reuse[0].written, "2026-11-20")
        self.fill("G-03 く", [("2026-11-10", "場面の形", "2026-11-11"), ("2026-11-20", "場面の形", "2026-11-25"),
                              ("2026-12-01", "場面の形", "2026-12-05")])
        events = {"G-03 く": [ev("2026-12-05", "G-03 く", "good")]}
        with mock.patch.object(q, "NAMELESS_THEMES", ("G",)):  # 読む形のテーマは CURRICULUM.md から読むので、ここで置く
            self.assertEqual(self.plan(events, ["G-03 く"]).reuse[0].written, "2026-11-10")

    def test_missing_other_form_is_written(self) -> None:
        self.fill("A-04 え", [("2026-11-10", "場面の形", "2026-11-11"), ("2026-12-01", "場面の形", "2026-12-05")])
        self.fill("A-05 お", [("2026-11-10", "場面の形", "2026-11-11"), ("2026-12-01", "名前の形", "2026-12-05")])
        self.fill("A-06 か", [("2026-11-10", "名前の形", "2026-11-11"), ("2026-12-01", "場面の形", "2026-12-05")])
        self.bank.find("A-06 か", "2026-11-10").meta.append(("使わない", "出題の側で外れた"))
        names = ["A-04 え", "A-05 お", "A-06 か"]
        plan = self.plan({n: [ev("2026-12-05", n, "good")] for n in names}, names)
        self.assertEqual([s.name for s in plan.reuse], ["A-05 お"])
        self.assertEqual(plan.forms, {"A-04 え": "名前の形", "A-06 か": "名前の形"})
        plan = self.plan({n: [ev("2026-12-05", n, "again")] for n in names}, names)
        self.assertEqual(plan.forms, {})  # 外れた概念は、止まった所に合わせて書く


class BuildTest(Base):
    def test_order_stamp_placed_date_and_missing(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-04", 記録="0"))
        self.fill("A-02 い", [("2026-11-20", "名前の形", "2026-11-21"), ("2026-12-01", "場面の形", "2026-12-05")])
        self.bank.find("A-02 い", "2026-11-20").meta.append(("見直し", "まだ"))
        events = {"A-02 い": [ev("2026-12-05", "A-02 い", "good")]}
        plan = self.plan(events, ["A-03 う", "A-02 い", "A-01 あ", "A-04 え"])
        new = q.parse(section("A-03 う", "2026-12-05"))[1]
        missing = q.build(plan, new, self.questions, self.bank, events, date(2026, 12, 5))
        self.assertEqual(missing, ["A-04 え"])
        head, secs = q.parse(self.questions.read_text())
        self.assertIn("3件", head)
        self.assertEqual([s.name for s in secs], ["A-03 う", "A-02 い", "A-01 あ"])
        self.assertEqual(secs[1].get("置いた日"), "2026-12-05")
        self.assertEqual(secs[1].get("見直し"), "まだ")
        self.assertIsNone(secs[1].get("出した日"))
        self.assertEqual([s.stamp for s in secs], [0, 1, 0])

    def test_build_stamps_unstamped_copy_and_flags_new(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-04"))
        events = {"A-01 あ": [ev("2026-12-03", "A-01 あ", "good")]}
        plan = self.plan(events, ["A-01 あ", "A-03 う"])
        q.build(plan, q.parse(section("A-03 う", "2026-12-05"))[1], self.questions, self.bank, events, date(2026, 12, 5))
        secs = q.parse(self.questions.read_text())[1]
        self.assertEqual([s.stamp for s in secs], [1, 0])
        self.assertEqual([s.get("見直し") for s in secs], [None, "まだ"])
        # 組み立てのあと、もう一度移しても何も動かない
        self.assertEqual(q.stash(self.questions, self.bank, events), [])
        self.assertEqual(len(q.parse(self.questions.read_text())[1]), 2)

    def test_unasked_section_out_of_targets_goes_to_bank(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-04", 記録="0") + section("A-02 い", "2026-12-04", 記録="0"))
        plan = self.plan({}, ["A-01 あ"])
        self.assertEqual(q.park(self.questions, plan, self.bank, {}), 1)
        got = self.reload().of("A-02 い")
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0].all("出した日"), [])

    def test_second_run_on_the_same_date_keeps_both(self) -> None:
        self.bank.put(q.parse(section("A-03 う", "2026-12-05", body="昼"))[1][0], "2026-12-05", "good", None)
        plan = self.plan({}, ["A-03 う"])
        q.build(plan, q.parse(section("A-03 う", "2026-12-05", body="夜"))[1], self.questions, self.bank, {}, date(2026, 12, 5))
        self.assertEqual(q.parse(self.questions.read_text())[1][0].written, "2026-12-05 別版")

    def test_build_again_with_added_sections(self) -> None:
        # 置けなかった概念を同じファイルに書き足して回し直せる。一度目に置いた節は、そのまま残る
        events: dict = {}
        new_path = section("A-03 う", "2026-12-05")
        plan = self.plan(events, ["A-03 う", "A-04 え"])
        q.build(plan, q.parse(new_path)[1], self.questions, self.bank, events, date(2026, 12, 5))
        plan = self.plan(events, ["A-03 う", "A-04 え"])
        new = q.parse(new_path + section("A-04 え", "2026-12-05"))[1]
        self.assertEqual(q.build(plan, new, self.questions, self.bank, events, date(2026, 12, 5)), [])
        self.assertEqual(len(q.parse(self.questions.read_text())[1]), 2)

    def test_new_section_must_be_tonights_and_clean(self) -> None:
        plan = self.plan({}, ["A-03 う"])
        for bad in (
            section("A-09 け", "2026-12-05"),  # 対象に無い
            section("A-03 う", "2026-11-20"),  # 元の書いた日のまま
            section("A-03 う", "2026-12-05", 出した日="2026-11-21 good"),  # 置き場の行を写した
        ):
            with self.assertRaises(SystemExit):
                q.build(plan, q.parse(bad)[1], self.questions, self.bank, {}, date(2026, 12, 5))


class SeedTest(Base):
    def test_seed_takes_the_version_live_on_the_day(self) -> None:
        v1 = "# 頭\n\n" + section("A-01 あ", "2026-11-28", body="朝の版") + section("A-02 い", "2026-11-28")
        v2 = "# 頭\n\n" + section("A-01 あ", "2026-11-28", body="夜の版") + section("A-03 う", "2026-11-28")
        versions = [("2026-11-28T04:48", v1), ("2026-11-28T23:07", v2)]
        events = {
            "A-01 あ": [ev("2026-11-28", "A-01 あ", "good", "11/28 の復習モードの1"), ev("2026-11-29", "A-01 あ", "good", "11/29 の復習モードの1")],
            "A-02 い": [{"d": "2026-11-28", "c": "A-02 い", "r": "due", "until": "2026-11-29", "src": "夜の復習モードの2"}],
            "A-03 う": [ev("2026-11-29", "A-03 う", "good", "C-19 の小問1")],
        }
        n = q.seed(self.bank, events, versions, {"A-02 い": {"11-28"}})
        self.assertEqual(n, 3)  # A-01 の朝の版と夜の版、A-02。A-03 は復習モードで出ていない
        bank = self.reload()
        got = {s.written: s for s in bank.of("A-01 あ")}
        self.assertEqual(set(got), {"2026-11-28", "2026-11-28 別版"})
        self.assertIn("朝の版", got["2026-11-28"].body)
        self.assertEqual(got["2026-11-28"].all("出した日"), ["2026-11-28 good"])
        self.assertEqual(got["2026-11-28 別版"].all("出した日"), ["2026-11-29 good"])
        self.assertEqual(got["2026-11-28"].get("見直し"), "まだ")
        self.assertIsNotNone(bank.of("A-02 い")[0].get("使わない"))
        self.assertEqual(bank.of("A-03 う"), [])

    def test_old_history_dates_only_from_review_mode(self) -> None:
        folder = self.tmp / "archive"
        folder.mkdir()
        (folder / "B.md").write_text(
            "## 履歴\n\n### B-01 か\n\n- 11/14 B-11 の小問6　出題の側で外れた（置き方。B-11:38）。出し直し 通った。\n"
            "- 12/2 の復習モードの8　理解の側で外れた（C-20:43）。12/3 の復習モードの4　出題の側で外れた（詰めすぎ）。\n"
        )
        self.assertEqual(q.archive_question_side(folder), {"B-01 か": {"12-03"}})


def full_section(name: str, written: str, form: str = "計算", **meta: str) -> str:
    extra = "".join(f"{k}{S}{v}\n" for k, v in meta.items())
    tag = name.split()[0]  # 問いの文には、概念の名前を入れない
    return (
        f"### {name}\n\n書いた日{S}{written}\n形{S}{form}\n{extra}\n"
        f"#### 問い\n\n{tag}の問い\n\n#### 答え\n\n{tag}の正解。芯の一文\n\n外れの選択肢{S}一つ\n\n"
        f"#### 外れたとき\n\n手順です。\n\n{tag}の練習\n\n答え{S}練習の正解（わけ）\n\n"
        f"#### 出し直し\n\n{tag}の出し直し\n\n答え{S}出し直しの正解\n"
    )


class BlindTest(Base):
    def test_sheet_has_no_answer_name_or_form(self) -> None:
        self.questions.write_text("# 頭\n\n" + full_section("B-03 ベイズの定理（全体で割る）", "2026-12-11", "計算（数を替えた）"))
        n, skipped = q.blind(self.questions, None, self.tmp / "out")
        sheet = (self.tmp / "out" / "sheet.md").read_text()
        self.assertEqual((n, skipped), (3, []))
        for hidden in ("正解", "芯の一文", "全体で割る", "計算（数を替えた）", "外れの選択肢", "書いた日"):
            self.assertNotIn(hidden, sheet)
        for shown in ("の問い", "手順です。", "の練習", "の出し直し"):
            self.assertIn(shown, sheet)
        key = (self.tmp / "out" / "key.md").read_text()
        self.assertIn("B-03 ベイズの定理（全体で割る）｜出し直し｜答え 出し直しの正解", key)
        self.assertIn("｜問い｜B-03の正解。芯の一文", key)

    def test_date_takes_written_or_placed_tonight(self) -> None:
        self.questions.write_text(
            "# 頭\n\n"
            + full_section("A-01 あ", "2026-12-11")
            + full_section("A-02 い", "2026-12-05", **{"置いた日": "2026-12-11"})
            + full_section("A-03 う", "2026-12-10")
            + full_section("A-04 え", "2026-12-11 別版")
        )
        n, _ = q.blind(self.questions, "2026-12-11", self.tmp / "out")
        key = (self.tmp / "out" / "key.md").read_text()
        self.assertEqual(n, 9)
        self.assertNotIn("A-03 う", key)
        for name in ("A-01 あ", "A-02 い", "A-04 え"):
            self.assertIn(name, key)

    def test_part_without_answer_line_is_left_out_and_reported(self) -> None:
        text = full_section("A-01 あ", "2026-12-11").replace(f"答え{S}練習の正解（わけ）", "練習の正解は書き忘れた")
        self.questions.write_text("# 頭\n\n" + text)
        n, skipped = q.blind(self.questions, None, self.tmp / "out")
        self.assertEqual((n, skipped), (2, ["A-01 あ（外れたとき）"]))
        self.assertNotIn("書き忘れた", (self.tmp / "out" / "sheet.md").read_text())

    def test_old_section_without_retry_part(self) -> None:
        self.questions.write_text("# 頭\n\n" + section("A-01 あ", "2026-12-01"))
        n, skipped = q.blind(self.questions, None, self.tmp / "out")
        self.assertEqual((n, skipped), (1, []))

    def test_numbers_do_not_follow_section_order(self) -> None:
        self.questions.write_text("# 頭\n\n" + "".join(full_section(f"A-0{i} あ", "2026-12-11") for i in range(1, 7)))
        q.blind(self.questions, "2026-12-11", self.tmp / "out")
        rows = (self.tmp / "out" / "key.md").read_text().splitlines()[1:]
        self.assertNotEqual([r.split("｜")[1] for r in rows], sorted(r.split("｜")[1] for r in rows))


class BriefTest(Base):
    def test_bundles_ledger_history_note_and_base(self) -> None:
        prep, notes = self.tmp, self.tmp / "notes"
        notes.mkdir()
        (prep / "B.md").write_text(
            "#### 戻る先の土台\n\n- 平均にする一手　ベイズの定理でも使う\n- ほかの一手　関係ない\n\n"
            "## 復習\n\n### B-03 ベイズの定理\n\n- ベイズの定理（全体で割る）　通ったとする形は、小さな数で割れること。糸はまだ無い\n"
        )
        (prep / "archive").mkdir()
        (prep / "archive" / "B.md").write_text("## 履歴\n\n### B-03 ベイズの定理（全体で割る）\n\n- 11/03 の復習　通った\n\n### B-04 ほか\n\n- 別\n")
        (notes / "B-03.md").write_text("## 概念表\n\n| 概念 | 英語 | 説明 |\n\n## 復習用の問い\n\n1. 猫の問い\n\n## 開いたままの問い\n\n持ち越しの話\n")
        name = "B-03 ベイズの定理（全体で割る）"
        base = q.parse(section(name, "2026-12-01", "計算", body="元の問い"))[1][0]
        plan = q.Plan([], [], [(name, base), ("A-01 あ", None)], [name, "A-01 あ"], {"A-01 あ": "名前の形"})
        events = {name: [ev("2026-12-04", name, "again", "12/4 の復習モードの2")]}
        self.bank.put(q.parse(section(name, "2026-11-20", "場面の形", body="#### 問い\n\n透けた問い\n\n#### 答え\n\n透けた答え"))[1][0], "2026-11-21", "again", "選択肢から答えが透けた")
        # 計算の土台のテーマは CURRICULUM.md から読むので、このテストでは B と決めておく（学習者の設定に寄りかからない）
        with mock.patch.object(q, "themes_of_key", return_value=("B",)):
            n = q.brief(plan, events, prep, notes, self.tmp / "out", date(2026, 12, 5), self.bank)
        text = (self.tmp / "out" / "brief.md").read_text()
        self.assertEqual(n, 2)
        first, second = text.split("## A-01 あ")
        for shown in (
            "今夜の日付 2026-12-05", f"## {name}", "書く形" + S + "指定なし", "通ったとする形は、小さな数で割れること",
            "- 平均にする一手", "2026-12-04" + S + "again" + S + "12/4 の復習モードの2", "- 11/03 の復習　通った",
            "1. 猫の問い", "数を替える元（書いた日 2026-12-01）", "元の問い",
            "使えなくなった問い（書いた日 2026-11-20。選択肢から答えが透けた）", "透けた問い",
        ):
            self.assertIn(shown, first)
        for hidden in ("ほかの一手", "- 別", "持ち越しの話", "| 概念 |", "透けた答え"):
            self.assertNotIn(hidden, first)
        for shown in ("書く形" + S + "名前の形", "台帳に行が無い", "記録に無い", "### ノートの概念表"):
            self.assertIn(shown, second)


if __name__ == "__main__":
    unittest.main()
