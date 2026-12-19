#!/usr/bin/env python3
"""期日の問いを置き場に貯めて、使い回す。

夜の仕込みの7が使う。出し終えた問いを prep/bank/<テーマ>.md に移し、次にその概念の期日が来た夜に、
新しく書くか、置き場の一問を出すかを決める。置き場は、この道具だけが読む。

節の形（prep/due-questions.md と置き場で同じ。「### 」から次の「### 」の前まで）
  ### <回 概念の名前>          prep/due.md の行の名前のまま
  書いた日　2026-12-04
  形　場面の形                  場面の形、名前の形、計算、一手。あとに（）で補いが付くことがある
  置いた日　2026-12-10          置き場から出した節だけ。prep/due-questions.md に置いた夜の日付
  記録　3                       prep/due-questions.md だけ。build が置いたときの、その概念の出来事の数
  出した日　2026-12-05 good     置き場だけ。学習者に出した日と、その日のその概念の評価（good、hard、again、due）
  使わない　<理由>              置き場だけ。この行のある問いは二度と出さない
  見直し　まだ                  まだ検査（解く役、読み手）の直しを入れ終えていない問い。build が今夜書いた節に付け、reviewed が消す
  #### 問い ... #### 答え ... #### 外れたとき ... #### 出し直し ...
                                「出し直し」は、復習モードで理解の側で外れたとき、ほかの問いを挟んでから
                                何も示さずに一度だけ出す問いと答え。無い節もある（古い形）。道具は中身を読まない

決まり（invariant）
  - 問いの身元は、概念の名前と「書いた日」の組。置き場に同じ組は一つ
  - 問いが「出た」とは、build がその節を置いたあとに記録（prep/recall.jsonl）に足されたその概念の出来事に、
    src に「復習モード」とあるものがあること。出した日は、そのはじめの出来事の日。日付では比べず、
    置いたときの出来事の数（「記録」の行）より後ろの行を見る。同じ日の朝に答えた分と、0時をまたぐ夜を取り違えないため
  - 置いたあとに足された出来事が、朝の前置きや小問のものだけなら、問いは出ていない。置き場へは、
    出した日を付けずに移す（まだ出していない問いとして、あとで使える）
  - 置き場から出すのは、いちばん新しい出来事の日の評価が good だけの概念。使ってよい問いは、
    「使わない」が無く、形が場面の形か名前の形で、その概念にいちばん最近出した問いではないもの。
    前に出した形と違う形の問いがあればそちらを先にし、その中でいちばん長く出していない一問を取る
  - 名前のある概念は、場面の形と名前の形の両方で問う。前に出した形がそのどちらかで、もう一方の形の
    使える問いが置き場に無ければ、置き場からは出さず、もう一方の形で書く概念として渡す。
    読む形のテーマ（CURRICULUM.md の「テーマの扱い」）の概念は名前の形を持たないので、これに当てない
  - 計算と一手の問いは、そのままは出さない。計算は、数を替える元として書く担当に渡す
  - 出した日の評価と「使わない」も、置いたあとに足された出来事だけで決める。その日の「復習モード」の
    出来事の src に「出題の側で外れた」とあれば、移すときに「使わない」を付ける
  - 記録は末尾に足すだけで、行を途中に入れたり消したりしない（出来事の数で読むため）
  - 対象から外れた、まだ出していない節は、build が出した日を付けずに置き場へ移す
  - 新しく書いた節の「書いた日」は今夜の日付。置き場の項目（出した日など）を持つ節は build が受け取らない

使い方
  python3 tools/questions.py stash                  出た問いを prep/due-questions.md から置き場へ移す
  python3 tools/questions.py pick --date 2026-12-05 対象（期日が翌日以前）を、写す、置き場から出す、書く、に分けて出す
  python3 tools/questions.py brief --date 2026-12-05 --out <作業ツリーの外のフォルダ>
                                                    問いを書くときに読む紙を出す。
                                                    brief.md に、pick が「書く」に分けた概念ごとの、書く形の指定、
                                                    台帳の行、戻る先の土台の行、履歴、ノートの復習用の問い、
                                                    名前の形ならノートの概念表、計算なら数を替える元、
                                                    置き場で「使わない」の付いた問いとその理由を束ねる
  python3 tools/questions.py build --date 2026-12-05 --new <新しく書いた節のファイル>
                                                    prep/due-questions.md を prep/due.md の順に組み立てる
  python3 tools/questions.py reviewed               検査の直しを入れ終えたら回す。prep/due-questions.md の「見直し　まだ」を消す
  python3 tools/questions.py ban "<回 概念の名前>" --why "<理由>" [--written 2026-12-04] [--all]
                                                    置き場の問いに「使わない」を付ける（既定は、いちばん最近出した一問）
  python3 tools/questions.py seed                   git の履歴から置き場を作る（はじめに一度だけ）
  python3 tools/questions.py blind --date 2026-12-11 --out <作業ツリーの外のフォルダ>
                                                    解く役（skill: night-run の solve.md）に渡す、答えを抜いた紙を出す。
                                                    --date は、書いた日か置いた日がその日の節。--all は全部の節。
                                                    sheet.md に、各節の「問い」と、「外れたとき」「出し直し」の
                                                    「答え」の行より前を、番号だけを付けて、順を混ぜて並べる
                                                    （概念の名前と「形」は答えを言うので載せない）。
                                                    key.md は親だけが読む。番号、概念、部分、節の答え
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

import labels
import settings

ROOT = Path(__file__).resolve().parent.parent
PREP = ROOT / "prep"
SEVERITY = {"again": 0, "hard": 1, "good": 2}
META_KEYS = ("書いた日", "形", "置いた日", "記録", "出した日", "使わない", "見直し")
BANK_ONLY = ("出した日", "使わない")
REVIEW_MODE = "復習モード"
REUSABLE_FORMS = ("場面の形", "名前の形")
SEP = "　"  # 項目名と中身のあいだの全角の空白


def themes_of(label: str, curriculum: Path | None = None) -> tuple[str, ...]:
    """CURRICULUM.md の「テーマの扱い」の「- <label>　G」の行からテーマの文字を読む。行が無ければ空。"""
    path = curriculum or ROOT / "CURRICULUM.md"
    if not path.exists():
        return ()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"-\s*{re.escape(label)}[\s　:：]+([^（(<]*)", line)
        if m:
            return tuple(t for t in re.split(r"[、,\s　]+", m.group(1).strip()) if t)
    return ()


def themes_of_key(key: str, curriculum: Path | None = None) -> tuple[str, ...]:
    """「テーマの扱い」の行を、学習者の言語の形でも読む（tools/labels.py の curriculum の鍵）。"""
    for form in labels.forms("curriculum", key):
        found = themes_of(form, curriculum)
        if found:
            return found
    return ()


def note_section(text: str, key: str) -> str:
    """ノートの節を、学習者の言語の見出しでも読む（tools/labels.py の note の鍵）。"""
    for form in labels.forms("note", key):
        found = section_of(text, "## " + form)
        if found:
            return found
    return ""


def nameless_themes(curriculum: Path | None = None) -> tuple[str, ...]:
    """名前の形を持たないテーマ（式の読む形のテーマ）。

    CURRICULUM.md の「テーマの扱い」の「- 読む形のテーマ　G」の行から読む。
    行が無ければ、どのテーマも名前の形を持つものとして扱う。
    """
    return themes_of_key("reading_form_theme", curriculum)


def basics_ledgers(prep: Path) -> str:
    """計算の土台のテーマ（「テーマの扱い」）の台帳の中身。行が無ければ空。"""
    texts = []
    for theme in themes_of_key("foundation_theme"):
        path = prep / f"{theme}.md"
        if path.exists():
            texts.append(path.read_text(encoding="utf-8"))
    return "\n".join(texts)


NAMELESS_THEMES = nameless_themes()


@dataclass
class Section:
    """問いの一節。meta は「項目名　中身」の行、body は「#### 」から後ろ。"""

    name: str
    meta: list[tuple[str, str]] = field(default_factory=list)
    body: str = ""

    def get(self, key: str) -> str | None:
        for k, v in self.meta:
            if k == key:
                return v
        return None

    def all(self, key: str) -> list[str]:
        return [v for k, v in self.meta if k == key]

    def drop(self, key: str) -> None:
        self.meta = [(k, v) for k, v in self.meta if k != key]

    @property
    def written(self) -> str:
        return self.get("書いた日") or ""

    @property
    def form(self) -> str:
        return (self.get("形") or "").split("（")[0].strip()

    @property
    def stamp(self) -> int | None:
        v = self.get("記録")
        return int(v) if v is not None else None

    @property
    def last_asked(self) -> str:
        days = [v.split()[0] for v in self.all("出した日")]
        return max(days) if days else ""

    def render(self) -> str:
        head = "\n".join(f"{k}{SEP}{v}" for k, v in self.meta)
        return f"### {self.name}\n\n{head}\n\n{self.body.strip()}\n"


def parse(text: str) -> tuple[str, list[Section]]:
    """ファイルの頭の文と、節の並びに分ける。"""
    parts = re.split(r"(?m)^### ", text)
    sections = []
    for part in parts[1:]:
        lines = part.split("\n")
        sec = Section(name=lines[0].strip())
        i = 1
        while i < len(lines) and not lines[i].startswith("#### "):
            line = lines[i].strip()
            if line:
                key, _, value = line.partition(SEP)
                if key not in META_KEYS:
                    sys.exit(f"節「{sec.name}」に読めない行 {line[:60]}")
                sec.meta.append((key, value.strip()))
            i += 1
        sec.body = "\n".join(lines[i:]).strip()
        if not sec.written:
            sys.exit(f"節「{sec.name}」に書いた日が無い")
        sections.append(sec)
    return parts[0], sections


def load_events(path: Path) -> dict[str, list[dict]]:
    by_concept: dict[str, list[dict]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            e = json.loads(line)
            by_concept.setdefault(e["c"], []).append(e)
    return by_concept


def day_rating(events: list[dict], day: str) -> str:
    """その日のその概念の評価。評価が無く due だけなら due。複数あれば、いちばん悪いもの。"""
    ratings = [e["r"] for e in events if e["d"] == day and e["r"] in SEVERITY]
    return min(ratings, key=SEVERITY.__getitem__) if ratings else "due"


def since_placed(sec: Section, events: list[dict]) -> list[dict]:
    """節を置いたあとに足された、その概念の出来事。「記録」の行が無い古い節は、書いた日より後の日付で読む。"""
    if sec.stamp is not None:
        return events[sec.stamp :]
    return [e for e in events if e["d"] > sec.written]


def asked_day(sec: Section, events: list[dict]) -> str | None:
    """問いが出た日。置いたあとの、復習モードのはじめの出来事の日。"""
    days = [e["d"] for e in since_placed(sec, events) if REVIEW_MODE in e.get("src", "")]
    return days[0] if days else None


def question_side(events: list[dict], day: str) -> bool:
    return any(
        e["d"] == day and REVIEW_MODE in e.get("src", "") and "出題の側で外れた" in e.get("src", "")
        for e in events
    )


def theme_of(name: str) -> str:
    return name[0]


class Bank:
    """置き場。テーマごとのファイルを、まとめて読んで、まとめて書く。"""

    def __init__(self, folder: Path):
        self.folder = folder
        self.sections: list[Section] = []
        if folder.exists():
            for path in sorted(folder.glob("?.md")):
                self.sections += parse(path.read_text(encoding="utf-8"))[1]

    def of(self, name: str) -> list[Section]:
        return [s for s in self.sections if s.name == name]

    def find(self, name: str, written: str) -> Section | None:
        for s in self.of(name):
            if s.written == written:
                return s
        return None

    def put(self, sec: Section, day: str | None, rating: str, ban: str | None) -> Section:
        """問いを置く。同じ身元があれば、本文をその版に替える。day があれば出した日を足す。"""
        old = self.find(sec.name, sec.written)
        if old is None:
            old = Section(name=sec.name, meta=[("書いた日", sec.written), ("形", sec.get("形") or "")])
            self.sections.append(old)
        old.body = sec.body
        if sec.get("見直し") is None:
            old.drop("見直し")
        elif old.get("見直し") is None:
            old.meta.append(("見直し", "まだ"))
        if day and f"{day} {rating}" not in old.all("出した日"):
            old.meta.append(("出した日", f"{day} {rating}"))
        if ban and old.get("使わない") is None:
            old.meta.append(("使わない", ban))
        return old

    def save(self) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        for theme in sorted({theme_of(s.name) for s in self.sections}):
            secs = [s for s in self.sections if theme_of(s.name) == theme]
            secs.sort(key=lambda s: (s.name, s.written))
            head = (
                f"# 問いの置き場（テーマ{theme}）\n\n"
                "tools/questions.py が、出し終えた期日の問いをここへ移す。道具だけが読み、手では書き換えない。\n\n"
            )
            (self.folder / f"{theme}.md").write_text(
                head + "\n".join(s.render() for s in secs), encoding="utf-8"
            )

    def latest_asked(self, name: str) -> Section | None:
        """その概念にいちばん最近出した問い。出した日が同じなら、書いた日の新しいほう。"""
        asked = [s for s in self.of(name) if s.last_asked]
        return max(asked, key=lambda s: (s.last_asked, s.written)) if asked else None

    def choose(self, name: str) -> Section | None:
        """置き場から出す一問。無ければ None。"""
        latest = self.latest_asked(name)
        ok = [
            s
            for s in self.of(name)
            if s is not latest and s.get("使わない") is None and s.form in REUSABLE_FORMS
        ]
        if not ok:
            return None
        other_form = [s for s in ok if latest is not None and s.form != latest.form]
        return min(other_form or ok, key=lambda s: (s.last_asked, s.written))

    def missing_form(self, name: str) -> str | None:
        """場面の形と名前の形のうち、前に出した形でないほうの使える問いが置き場に無ければ、その形。"""
        latest = self.latest_asked(name)
        if latest is None or latest.form not in REUSABLE_FORMS or theme_of(name) in NAMELESS_THEMES:
            return None
        other = next(f for f in REUSABLE_FORMS if f != latest.form)
        usable = any(s.form == other and s.get("使わない") is None for s in self.of(name))
        return None if usable else other

    def calc_base(self, name: str) -> Section | None:
        """数を替える元にする計算の問い。いちばん最近出したもの。"""
        ok = [s for s in self.of(name) if s.form == "計算" and s.get("使わない") is None]
        return max(ok, key=lambda s: (s.last_asked, s.written)) if ok else None


def targets(due_path: Path, today: date) -> list[str]:
    """prep/due.md のうち、期日が翌日以前の概念を、並びのまま。"""
    limit = (today + timedelta(days=1)).isoformat()
    names = []
    for line in due_path.read_text(encoding="utf-8").splitlines():
        m = re.match(rf"- (\d{{4}}-\d\d-\d\d){SEP}(.+?){SEP}外れ\d+{SEP}前回 ", line)
        if m and m.group(1) <= limit:
            names.append(m.group(2))
    return names


def latest_good(events: list[dict]) -> bool:
    """いちばん新しい出来事の日の評価が good だけか。"""
    if not events:
        return False
    last = max(e["d"] for e in events)
    return all(e["r"] == "good" for e in events if e["d"] == last)


def stash(questions: Path, bank: Bank, events: dict[str, list[dict]]) -> list[str]:
    """置いたあとに出来事の足された節を置き場へ移し、prep/due-questions.md には、動きの無い節だけを残す。"""
    if not questions.exists():
        return []
    head, sections = parse(questions.read_text(encoding="utf-8"))
    kept, moved = [], []
    for sec in sections:
        ev = events.get(sec.name, [])
        if not since_placed(sec, ev):
            kept.append(sec)
            continue
        day = asked_day(sec, ev)
        after = since_placed(sec, ev)  # 置く前の同じ日の出来事は、前の問いのもの
        ban = "出題の側で外れた" if day and question_side(after, day) else None
        rating = day_rating(after, day) if day else ""
        sec.drop("置いた日")
        sec.drop("記録")
        bank.put(sec, day, rating, ban)
        note = f"{day} {rating}{'、使わない' if ban else ''}" if day else "出ていない。別の場面でこの概念に出来事があった"
        moved.append(f"{sec.name}（{note}）")
    bank.save()
    questions.write_text(head + "\n".join(s.render() for s in kept), encoding="utf-8")
    return moved


@dataclass
class Plan:
    copy: list[Section]
    reuse: list[Section]
    write: list[tuple[str, Section | None]]  # 概念と、計算なら数を替える元
    order: list[str]
    forms: dict[str, str] = field(default_factory=dict)  # 書く概念のうち、形の決まっているもの


def pick(questions: Path, due: Path, bank: Bank, events: dict[str, list[dict]], today: date) -> Plan:
    live = {}
    if questions.exists():
        for sec in parse(questions.read_text(encoding="utf-8"))[1]:
            if not since_placed(sec, events.get(sec.name, [])):
                live[sec.name] = sec
    plan = Plan([], [], [], targets(due, today))
    for name in plan.order:
        if name in live:
            plan.copy.append(live[name])
            continue
        good = latest_good(events.get(name, []))
        want = bank.missing_form(name) if good else None
        chosen = bank.choose(name) if good and want is None else None
        if chosen is not None:
            plan.reuse.append(chosen)
        else:
            plan.write.append((name, bank.calc_base(name)))
            if want is not None:
                plan.forms[name] = want
    return plan


def park(questions: Path, plan: Plan, bank: Bank, events: dict[str, list[dict]]) -> int:
    """対象から外れた、まだ出していない節を、出した日を付けずに置き場へ移す（build が上書きする前に）。"""
    if not questions.exists():
        return 0
    n = 0
    for sec in parse(questions.read_text(encoding="utf-8"))[1]:
        if sec.name not in plan.order and not since_placed(sec, events.get(sec.name, [])):
            sec.drop("置いた日")
            sec.drop("記録")
            bank.put(sec, None, "", None)
            n += 1
    bank.save()
    return n


def build(
    plan: Plan,
    new: list[Section],
    questions: Path,
    bank: Bank,
    events: dict[str, list[dict]],
    today: date,
) -> list[str]:
    """prep/due-questions.md を組み立てる。書けなかった概念の名前を返す（その節は置かない）。

    新しく書いた節は、対象の概念ならどの分け方の節にも勝つ（書き足して回し直せる）。
    """
    by_name = {s.name: s for s in plan.copy}
    for sec in plan.reuse:
        out = Section(sec.name, [("書いた日", sec.written), ("形", sec.get("形") or "")], sec.body)
        out.meta.append(("置いた日", today.isoformat()))
        if sec.get("見直し"):
            out.meta.append(("見直し", "まだ"))
        by_name[sec.name] = out
    fresh = set()
    for sec in new:
        if sec.name not in plan.order:
            sys.exit(f"新しく書いた節「{sec.name}」は、対象に無い（見出しは prep/due.md の名前のまま）")
        if sec.written != today.isoformat():
            sys.exit(f"新しく書いた節「{sec.name}」の書いた日が今夜（{today.isoformat()}）でない")
        extra = [k for k, _ in sec.meta if k not in ("書いた日", "形")]
        if extra:
            sys.exit(f"新しく書いた節「{sec.name}」に、書く担当が書かない行がある {'、'.join(extra)}")
        same = bank.find(sec.name, sec.written)
        if same is not None and same.body != sec.body:
            # 同じ日付で仕込みを二度回した。置き場の問いと身元が重ならないように、書いた日に印を足す
            sec.meta = [(k, v + " 別版" if k == "書いた日" else v) for k, v in sec.meta]
        sec.meta.append(("見直し", "まだ"))
        by_name[sec.name] = sec
        fresh.add(sec.name)
    for name, sec in by_name.items():
        if sec.stamp is None or name in fresh:
            sec.drop("記録")
            sec.meta.append(("記録", str(len(events.get(name, [])))))
    missing = [n for n in plan.order if n not in by_name]
    placed = [by_name[n] for n in plan.order if n in by_name]
    limit = (today + timedelta(days=1)).isoformat()
    head = (
        f"# 期日の問い（{today.isoformat()} の夜に書いた。期日が {limit} 以前の{len(placed)}件）\n\n"
        "夜の仕込みが prep/due.md から書いた。並びは prep/due.md と同じで、一概念に一つ。"
        "復習モードは、概念の見出しがあれば「問い」をそのまま出し、答え合わせに「答え」を使い、"
        "理解の側で外れたら「外れたとき」を使い、「出し直し」があれば、ほかの問いを挟んでから"
        "何も示さずに一度だけ出す。\n\n"
    )
    questions.write_text(head + "\n".join(s.render() for s in placed), encoding="utf-8")
    return missing


def reviewed(questions: Path) -> int:
    head, sections = parse(questions.read_text(encoding="utf-8"))
    n = sum(1 for s in sections if s.get("見直し"))
    for s in sections:
        s.drop("見直し")
    questions.write_text(head + "\n".join(s.render() for s in sections), encoding="utf-8")
    return n


def split_body(body: str) -> dict[str, str]:
    """節の本文を「#### 」の小見出しごとに分ける。"""
    out: dict[str, str] = {}
    for part in re.split(r"(?m)^#### ", body)[1:]:
        head, _, rest = part.partition("\n")
        out[head.strip()] = rest.strip()
    return out


@dataclass
class BlindItem:
    """答えを抜いた一問。text は解く役に見せる文、answer は親が突き合わせる節の答え。"""

    name: str
    part: str
    text: str
    answer: str


def blind_items(sections: list[Section]) -> tuple[list[BlindItem], list[str]]:
    """節から、答えを抜いた問いを取り出す。「答え」の行が見つからない部分は載せず、名前を返す。"""
    items, skipped = [], []
    for sec in sections:
        parts = split_body(sec.body)
        if parts.get("問い") and parts.get("答え"):
            items.append(BlindItem(sec.name, "問い", parts["問い"], parts["答え"].split("\n\n")[0]))
        else:
            skipped.append(f"{sec.name}（問い）")
        for part in ("外れたとき", "出し直し"):
            if part not in parts:
                continue
            m = re.search(r"(?m)^答え.*(?:\n(?!\n).*)*", parts[part])
            text = parts[part][: m.start()].strip() if m else ""
            if not text:
                skipped.append(f"{sec.name}（{part}）")
                continue
            items.append(BlindItem(sec.name, part, text, m.group(0).strip()))
    return items, skipped


def render_sheet(items: list[BlindItem]) -> tuple[str, str]:
    """答えを抜いた紙と、親だけが読む対応の表。番号は並びのまま1から。"""
    sheet = [f"# 問い（{len(items)}問。答えは付いていません）\n"]
    key = ["番号｜概念｜部分｜節の答え"]
    for n, item in enumerate(items, 1):
        sheet.append(f"## {n}\n\n{item.text}\n")
        key.append(f"{n}｜{item.name}｜{item.part}｜{' '.join(item.answer.split())}")
    return "\n".join(sheet), "\n".join(key) + "\n"


def blind(questions: Path, day: str | None, out: Path) -> tuple[int, list[str]]:
    """解く役に渡す紙を out/sheet.md に、対応の表を out/key.md に書く。day が None なら全部の節。"""
    sections = parse(questions.read_text(encoding="utf-8"))[1]
    if day is not None:
        sections = [s for s in sections if s.written.startswith(day) or s.get("置いた日") == day]
    items, skipped = blind_items(sections)
    random.Random(day or "all").shuffle(items)  # 同じ節の「外れたとき」の手がかりが、隣の番号に並ばないように
    sheet, key = render_sheet(items)
    out.mkdir(parents=True, exist_ok=True)
    (out / "sheet.md").write_text(sheet, encoding="utf-8")
    (out / "key.md").write_text(key, encoding="utf-8")
    return len(items), skipped


def archive_question_side(folder: Path) -> dict[str, set[str]]:
    """prep/archive/ の古い履歴から、概念ごとに、復習モードで出題の側で外れた日（MM-DD）を拾う。"""
    out: dict[str, set[str]] = {}
    for path in sorted(folder.glob("?.md")):
        name = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                name = line[4:].strip()
            elif line.startswith("## "):
                name = None
            elif name and line.startswith("- "):
                # 一行に日付つきの文がいくつも並ぶ。日付から次の日付の前までを一つの出来事として読む
                marks = list(re.finditer(r"(?<![\d/:])(\d{1,2})/(\d{1,2})(?![\d/])", line))
                for i, m in enumerate(marks):
                    end = marks[i + 1].start() if i + 1 < len(marks) else len(line)
                    part = line[m.start() : end]
                    if "出題の側で外れた" in part and REVIEW_MODE in part:
                        out.setdefault(name, set()).add(f"{int(m.group(1)):02d}-{int(m.group(2)):02d}")
    return out


def seed(
    bank: Bank,
    events: dict[str, list[dict]],
    versions: list[tuple[str, str]],
    old_side: dict[str, set[str]],
) -> int:
    """prep/due-questions.md の古い版から、復習モードで出た問いを置き場に入れる。

    versions は（commit の日本時間「2026-12-04T22:53」、中身）を古い順に。ある日に出た問いは、
    その日の朝6時より前の、いちばん新しい版にある節。
    """
    count = 0
    for name, evs in sorted(events.items()):
        for day in sorted({e["d"] for e in evs if REVIEW_MODE in e.get("src", "")}):
            before = [text for stamp, text in versions if stamp < f"{day}T06:00"]
            if not before:
                continue
            sec = next((s for s in parse(before[-1])[1] if s.name == name), None)
            if sec is None:
                continue
            old = bank.find(name, sec.written)
            if old is not None and old.body != sec.body:
                # 同じ日に二度書かれた古い版。身元が重なるので、書いた日に印を足して別の問いとして置く
                sec.meta = [(k, v + " 別版" if k == "書いた日" else v) for k, v in sec.meta]
            ban = None
            if question_side(evs, day) or day[5:] in old_side.get(name, set()):
                ban = "出題の側で外れた"
            is_new = bank.find(name, sec.written) is None
            for key in ("置いた日", "記録"):
                sec.drop(key)
            sec.meta.append(("見直し", "まだ"))
            bank.put(sec, day, day_rating(evs, day), ban)
            count += is_new
    bank.save()
    return count


def git_versions(path: str) -> list[tuple[str, str]]:
    log = subprocess.run(
        ["git", "log", "--reverse", "--format=%H %cd", "--date=format-local:%Y-%m-%dT%H:%M", "--", path],
        cwd=ROOT, capture_output=True, text=True, check=True, env={**os.environ, "TZ": settings.tz_name()},
    ).stdout.splitlines()
    out = []
    for line in log:
        h, stamp = line.split()
        r = subprocess.run(["git", "show", f"{h}:{path}"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode == 0:
            out.append((stamp, r.stdout))
    return out


def section_of(text: str, head: str) -> str:
    """Markdown の文から、head の見出しの節の中身（次の同じ深さ以上の見出しの前まで）を取り出す。"""
    depth = len(head) - len(head.lstrip("#"))
    out, on = [], False
    for line in text.splitlines():
        if on and re.match(rf"#{{1,{depth}}} ", line):
            break
        if on:
            out.append(line)
        elif line.strip() == head:
            on = True
    return "\n".join(out).strip()


def brief_block(
    name: str, base: Section | None, form: str | None, events: list[dict], prep: Path, notes: Path, banned: list[Section]
) -> str:
    """書く概念一つぶんの材料。書く担当が、台帳、記録、ノートを自分で引かずに済むように束ねる。"""
    lesson, _, concept = name.partition(" ")
    theme = theme_of(name)
    ledger = prep / f"{theme}.md"
    ledger_text = ledger.read_text(encoding="utf-8") if ledger.exists() else ""
    row = next((l for l in ledger_text.splitlines() if l.startswith(f"- {concept}　通ったとする形")), "")
    out = [f"## {name}\n", f"書く形{SEP}{form}" if form else f"書く形{SEP}指定なし（台帳の行と履歴から決める）"]
    out.append(f"\n### 台帳の行\n\n{row or '台帳に行が無い'}")
    short = concept.split("（")[0]
    basics = [
        l for l in section_of(basics_ledgers(prep), "#### 戻る先の土台").splitlines()
        if l.startswith("- ") and short in l
    ]
    if basics:
        out.append("\n### 戻る先の土台（概念の名前が出る行）\n\n" + "\n".join(basics))
    rows = [f"- {e['d']}　{'due→' + e['until'] if e['r'] == 'due' else e['r']}　{e.get('src', '')}" for e in events]
    out.append("\n### 履歴\n\n" + ("\n".join(rows) if rows else "記録に無い"))
    archive = prep / "archive" / f"{theme}.md"
    old = section_of(section_of(archive.read_text(encoding="utf-8"), "## 履歴") if archive.exists() else "", f"### {name}")
    if old:
        out.append(f"\n### 古い履歴（2026-12-05 より前の文面）\n\n{old}")
    note = notes / f"{lesson}.md"
    note_text = note.read_text(encoding="utf-8") if note.exists() else ""
    asked = note_section(note_text, "review_questions")
    out.append(f"\n### ノートの復習用の問い（notes/{lesson}.md）\n\n{asked or 'ノートに無い'}")
    if form == "名前の形":
        out.append(f"\n### ノートの概念表\n\n{note_section(note_text, 'concept_table') or 'ノートに無い'}")
    if base is not None:
        out.append(f"\n### 数を替える元（書いた日 {base.written}）\n\n{base.body.strip()}")
    for sec in banned:
        asked = split_body(sec.body).get("問い", "")
        out.append(f"\n### 使えなくなった問い（書いた日 {sec.written}。{sec.get('使わない')}）\n\n{asked}")
    return "\n".join(out) + "\n"


def brief(plan: Plan, events: dict[str, list[dict]], prep: Path, notes: Path, out: Path, today: date, bank: Bank) -> int:
    """問いを書くときに読む紙を out/brief.md に書く。「書く」に分かれた概念ごとに、材料を一つの節に束ねる。"""
    blocks = [
        brief_block(
            name, base, plan.forms.get(name), events.get(name, []), prep, notes,
            [sec for sec in bank.of(name) if sec.get("使わない") is not None],
        )
        for name, base in plan.write
    ]
    head = f"# 今夜書く概念（{len(blocks)}件。今夜の日付 {today.isoformat()}）\n\n"
    out.mkdir(parents=True, exist_ok=True)
    (out / "brief.md").write_text(head + "\n".join(blocks), encoding="utf-8")
    return len(blocks)


def main() -> int:
    p = argparse.ArgumentParser(description="期日の問いを置き場に貯めて、使い回す")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stash")
    sub.add_parser("reviewed")
    for name in ("pick", "build", "brief"):
        sp = sub.add_parser(name)
        sp.add_argument("--date", required=True, help="今夜の日付（期日の一覧を作った日）")
        if name == "build":
            sp.add_argument("--new", help="新しく書いた節を並べたファイル")
        if name == "brief":
            sp.add_argument("--out", required=True, help="紙を置くフォルダ（作業ツリーの外）")
    sp = sub.add_parser("ban")
    sp.add_argument("concept")
    sp.add_argument("--why", required=True)
    sp.add_argument("--written")
    sp.add_argument("--all", action="store_true")
    sub.add_parser("seed")
    sp = sub.add_parser("blind")
    pick_which = sp.add_mutually_exclusive_group(required=True)
    pick_which.add_argument("--date", help="書いた日か置いた日がこの日の節だけ")
    pick_which.add_argument("--all", action="store_true", help="全部の節")
    sp.add_argument("--out", required=True, help="紙と対応の表を置くフォルダ（作業ツリーの外）")
    args = p.parse_args()

    questions, due = PREP / "due-questions.md", PREP / "due.md"
    bank = Bank(PREP / "bank")
    events = load_events(PREP / "recall.jsonl")

    if args.cmd == "blind":
        n, skipped = blind(questions, None if args.all else args.date, Path(args.out))
        print(f"{args.out}/sheet.md に {n} 問、{args.out}/key.md に番号と節の対応（親だけが読む）")
        for name in skipped:
            print(f"  載せなかった（「答え」の行が見つからない）　{name}")
        return 0

    if args.cmd == "stash":
        moved = stash(questions, bank, events)
        unasked = sum("出ていない" in line for line in moved)
        print(f"置き場へ移した {len(moved)} 件（うち、出ていないと読んだ {unasked} 件。今日の復習モードの分が"
              "ここに入っていたら、記録の src に「復習モード」の語が無い）")
        for line in moved:
            print(f"  {line}")
    elif args.cmd in ("pick", "build", "brief"):
        today = date.fromisoformat(args.date)
        plan = pick(questions, due, bank, events, today)
        if args.cmd == "brief":
            n = brief(plan, events, PREP, ROOT / "notes", Path(args.out), today, bank)
            print(f"{args.out}/brief.md に、書く概念 {n} 件の材料")
        elif args.cmd == "pick":
            print(f"対象 {len(plan.order)} 件。写す {len(plan.copy)}、置き場から出す {len(plan.reuse)}、書く {len(plan.write)}")
            print("\n## 検査に回す（今夜書く節のほかに。まだ検査を通していない問い）")
            for sec in plan.copy + plan.reuse:
                if sec.get("見直し"):
                    print(f"- {sec.name}")
            print("\n## 置き場から出す")
            for sec in plan.reuse:
                flag = "　見直し まだ" if sec.get("見直し") else ""
                print(f"- {sec.name}　書いた日 {sec.written}　{sec.form}{flag}")
            print("\n## 書く（計算で元のある概念は、元の問いの数と物だけを替える）")
            for name, base in plan.write:
                form = f"　{plan.forms[name]}で書く" if name in plan.forms else ""
                print(f"- {name}{form}" + (f"　元 書いた日 {base.written}" if base else ""))
            bases = [b for _, b in plan.write if b]
            if bases:
                print("\n## 数を替える元（書く節の書いた日は今夜の日付にする）\n")
                for b in bases:
                    print(f"### {b.name}\n\n{b.body}\n")
        else:
            new = parse(Path(args.new).read_text(encoding="utf-8"))[1] if args.new else []
            parked = park(questions, plan, bank, events)
            missing = build(plan, new, questions, bank, events, today)
            print(f"prep/due-questions.md を書いた。置けなかった概念 {len(missing)} 件、対象から外れて置き場へ移した {parked} 件")
            for name in missing:
                print(f"  {name}")
    elif args.cmd == "ban":
        mine = bank.of(args.concept)
        if args.written:
            mine = [s for s in mine if s.written == args.written]
        elif not args.all and mine:
            latest = bank.latest_asked(args.concept)
            mine = [latest] if latest else []
        if not mine:
            sys.exit(f"置き場に「{args.concept}」の、出したことのある問いが無い（朝の前置きや小問の問いは置き場に無い）")
        for sec in mine:
            if sec.get("使わない") is None:
                sec.meta.append(("使わない", args.why))
        bank.save()
        print(f"「使わない」を付けた {len(mine)} 件")
    elif args.cmd == "reviewed":
        print(f"「見直し　まだ」を消した {reviewed(questions)} 件")
    elif args.cmd == "seed":
        n = seed(bank, events, git_versions("prep/due-questions.md"), archive_question_side(PREP / "archive"))
        print(f"置き場に入れた {n} 件、概念 {len({s.name for s in bank.sections})}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
