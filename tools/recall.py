#!/usr/bin/env python3
"""復習の期日を、出来事の記録から FSRS で出す。

正本は prep/recall.jsonl。一行が一つの出来事で、状態は持たない。
毎回、記録を頭から読み直して期日を出すので、設定を変えても計算し直せる。

出来事の形（JSON、一行に一つ）
  {"d": "2026-11-15", "c": "<概念>", "r": "good" | "hard" | "again", "src": "<どの回のどの問いか>"}
  {"d": "2026-11-15", "c": "<概念>", "r": "due", "until": "2026-11-16", "src": "..."}

  src    その概念の履歴の一文。どの問いか、出した形（場面、名前、計算、一手）、結果、学習者の言葉、
         ノートの出典（C-20:39 のように）。台帳は履歴を持たず、あとで問いを書く担当はこの一文を読む。
         2026-12-05 より前の出来事は src が短く、中身は prep/archive/<テーマ>.md の「## 履歴」にある。
         弱点克服モードで扱った日の again は、src を「弱点克服モード」で始め、止まった一手、選んだ外れの選択肢、
         どの段まで通ったか、全体の形の一つ目と、同じセッションで確かめに出した二つ目が、何も示されずに
         通ったかを一行に書く（「復習モード」の語は入れない。weak はこの行を数えない）

  c      台帳の「復習」の、回と概念の名前。「B-12 KL ダイバージェンス（交差エントロピー − エントロピー）」
         のように、### の回の番号、半角の空白、箇条の頭から「　通ったとする形」の前まで
  good   手順も式も示されずに通った
  hard   通ったが、聞き直しや迷いがあった。あとの回の小問で部品として使って通った
  again  理解の側で外れた、手順や式を示されて通った、自分から中身を尋ねた
  due    記憶の状態は変えず、期日だけを until に置く（出題の側の外れを翌日に戻す、
         届いた日に問いが無かった概念のはじめの期日、など）。次の評価が来るまで効く。
         同じ日に評価があれば、評価のほうが期日を決める

読み直しの決まり（invariant）
  - 一つの概念の一日の評価は一つ。同じ日に複数あれば、いちばん悪いものを取る
    （again > hard > good）。外れた日の出し直しで通っても、その日は again のまま
  - 分単位の学習ステップと間隔のゆらぎは切る。同じ記録からは同じ期日が出る

使い方
  python3 tools/recall.py due [--date 2026-11-27] [--days 7]   期日の一覧を標準出力へ
  python3 tools/recall.py check                                 台帳の概念と記録の概念を突き合わせる
  python3 tools/recall.py history "<概念>" ... [--last 3]       概念ごとの出来事を古い順に出す（fsrs は要らない）
  python3 tools/recall.py weak [--days 5] [--min 3]             評価のあった直近の日のうち again の日が多い概念を、
                                                                多い順に出す（fsrs は要らない。弱点克服モードの候補選び）
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import settings

ROOT = Path(__file__).resolve().parent.parent
EVENTS = ROOT / "prep" / "recall.jsonl"
LEDGERS = tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # テーマは増える。台帳の無い文字は読み飛ばす
DESIRED_RETENTION = 0.9
SEVERITY = {"again": 0, "hard": 1, "good": 2}


@dataclass
class Concept:
    name: str
    due: date | None = None
    lapses: int = 0
    last_day: date | None = None
    last_rating: str | None = None


def load_events(path: Path = EVENTS) -> list[dict]:
    """記録を読む。読めない行があれば、ファイル名と行番号を言って止まる。"""
    if not path.exists():
        sys.exit(f"{path} が無い")
    events = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
            ok = e["r"] in (*SEVERITY, "due") and isinstance(e["c"], str)
            day = date.fromisoformat(e["d"])
            if e["r"] == "due":
                ok = ok and date.fromisoformat(e["until"]) >= day
        except (ValueError, KeyError, TypeError):
            ok = False
        if not ok:
            sys.exit(f"{path.name}:{n} 読めない出来事 {line[:80]}")
        events.append(e)
    return events


def replay(events: list[dict]) -> dict[str, Concept]:
    """記録を頭から読み直し、概念ごとの期日を出す。"""
    from fsrs import Card, Rating, Scheduler

    rating = {"again": Rating.Again, "hard": Rating.Hard, "good": Rating.Good}
    scheduler = Scheduler(
        desired_retention=DESIRED_RETENTION,
        learning_steps=(),
        relearning_steps=(),
        enable_fuzzing=False,
    )
    by_concept: dict[str, dict[date, dict]] = {}
    for e in events:
        day = by_concept.setdefault(e["c"], {}).setdefault(
            date.fromisoformat(e["d"]), {"rating": None, "until": None}
        )
        if e["r"] == "due":
            day["until"] = date.fromisoformat(e["until"])
        elif day["rating"] is None or SEVERITY[e["r"]] < SEVERITY[day["rating"]]:
            day["rating"] = e["r"]

    out: dict[str, Concept] = {}
    for name, days in by_concept.items():
        c = Concept(name)
        card = None
        for d in sorted(days):
            r, until = days[d]["rating"], days[d]["until"]
            if until is not None:
                c.due = until
            if r is not None:
                when = datetime(d.year, d.month, d.day, tzinfo=timezone.utc)
                card, _ = scheduler.review_card(card or Card(due=when), rating[r], review_datetime=when)
                c.due = card.due.date()
                c.last_day, c.last_rating = d, r
                c.lapses += r == "again"
        out[name] = c
    return out


def ledger_concepts() -> list[str]:
    """台帳の「復習」の節から、回と概念の名前を拾う。"""
    names = []
    for t in LEDGERS:
        p = ROOT / "prep" / f"{t}.md"
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        if "\n## 復習" not in text:
            continue
        lesson = None
        for line in text[text.index("\n## 復習") :].split("\n"):
            m = re.match(r"### ([A-Z]-\d\d)", line)
            if m:
                lesson = m.group(1)
            elif line.startswith("- ") and "　通ったとする形" in line and lesson:
                names.append(f"{lesson} {line[2:].split('　通ったとする形')[0]}")
    return names


def cmd_due(args: argparse.Namespace) -> int:
    today = date.fromisoformat(args.date) if args.date else settings.today()
    limit = today + timedelta(days=args.days)
    concepts = replay(load_events())
    rows = sorted(((c.due, c) for c in concepts.values() if c.due and c.due <= limit), key=lambda r: (r[0], r[1].name))
    print(f"# 期日の一覧（{today.isoformat()} に作った。{limit.isoformat()} までの分）")
    print()
    print(
        "tools/recall.py が prep/recall.jsonl から出した。夜の仕込みだけが書き、手では書き換えない。"
        "行は、期日、概念、again の付いた日数（外れ）、前回の評価。"
    )
    print()
    for due, c in rows:
        last = f"{c.last_day.month}/{c.last_day.day} {c.last_rating}" if c.last_day else "まだ評価なし"
        print(f"- {due.isoformat()}　{c.name}　外れ{c.lapses}　前回 {last}")
    return 0


def day_ratings(events: list[dict]) -> dict[str, dict[date, str]]:
    """概念ごとに、評価のあった日とその日の評価（いちばん悪いもの）。due の出来事は数えない。"""
    out: dict[str, dict[date, str]] = {}
    for e in events:
        if e["r"] == "due":
            continue
        days = out.setdefault(e["c"], {})
        d = date.fromisoformat(e["d"])
        if d not in days or SEVERITY[e["r"]] < SEVERITY[days[d]]:
            days[d] = e["r"]
    return out


def cmd_weak(args: argparse.Namespace) -> int:
    """評価のあった直近 days 日のうち、again の日が min 以上の概念を、again の日の多い順に出す。

    続けての again で数えないのは、一手の形で通った hard や、間の一日の good で途切れるため。
    弱点克服モードの again の行（src が「弱点克服モード」で始まる）は数えない。扱った日を必ず外れにする行で、
    数えると、通しきった概念ほど候補の上に残る。
    同じ数なら、いちばん新しい評価の日が新しい順、次に again の付いた日数の多い順。
    """
    events = [e for e in load_events() if not e.get("src", "").startswith("弱点克服モード")]
    rows = []
    for name, days in day_ratings(events).items():
        recent = [days[d] for d in sorted(days)[-args.days :]]
        n = recent.count("again")
        if n >= args.min:
            last = max(days)
            lapses = sum(r == "again" for r in days.values())
            rows.append((-n, -last.toordinal(), -lapses, name, len(recent), last, days[last]))
    rows.sort()
    print(f"# 弱点の候補（評価のあった直近{args.days}日のうち again が{args.min}日以上）")
    print()
    for neg_n, _, neg_lapses, name, k, last, r in rows:
        print(f"- {name}　again {-neg_n}/{k}日　外れ{-neg_lapses}　前回 {last.month}/{last.day} {r}")
    return 0


def cmd_history(args: argparse.Namespace) -> int:
    """概念ごとの出来事を古い順に出す。記録に無い名前があれば、それを言って終了コード1。"""
    events = load_events()
    missing = 0
    for name in args.names:
        rows = [e for e in events if e["c"] == name]
        if not rows:
            print(f"### {name}\n\n記録に無い（名前は台帳の回の番号と箇条の頭のまま書く）\n")
            missing += 1
            continue
        shown = rows[-args.last :] if args.last else rows
        older = len(rows) - len(shown)
        print(f"### {name}\n")
        if older:
            print(f"（それより前に {older} 件）")
        for e in shown:
            r = f"due→{e['until']}" if e["r"] == "due" else e["r"]
            print(f"- {e['d']}　{r}　{e.get('src', '')}")
        print()
    return 1 if missing else 0


def cmd_check(_: argparse.Namespace) -> int:
    ledger = ledger_concepts()
    recorded = replay(load_events())
    dup = sorted({n for n in ledger if ledger.count(n) > 1})
    unknown = sorted(set(recorded) - set(ledger))
    unscheduled = sorted(n for n in ledger if n not in recorded or recorded[n].due is None)
    for label, names in (
        ("台帳で名前が重なっている概念", dup),
        ("記録にあって台帳に無い概念（名前が変わった）", unknown),
        ("台帳にあって期日の無い概念（届いたら出来事を足す）", unscheduled),
    ):
        if names:
            print(f"{label}　{len(names)}件")
            for n in names:
                print(f"  {n}")
    print(f"台帳 {len(ledger)}件、記録 {len(recorded)}件")
    return 1 if dup or unknown else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="復習の期日を、出来事の記録から FSRS で出す。")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("due")
    d.add_argument("--date")
    d.add_argument("--days", type=int, default=7)
    d.set_defaults(fn=cmd_due)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    h = sub.add_parser("history")
    h.add_argument("names", nargs="+")
    h.add_argument("--last", type=int, default=0)
    h.set_defaults(fn=cmd_history)
    w = sub.add_parser("weak")
    w.add_argument("--days", type=int, default=5)
    w.add_argument("--min", type=int, default=3)
    w.set_defaults(fn=cmd_weak)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
