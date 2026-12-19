#!/usr/bin/env python3
"""定着の地図を、出来事の記録から描く。テーマごとに一枚。

正本は prep/recall.jsonl と prep/map/chains.json。状態は持たず、毎回記録から計算し直す。
絵は道具が描き、LLM は描かない。計画は docs/plans/retention-map.md。

絵の読み方（凡例と同じ）
  点の大きさ        いちばん新しい評価から次の期日までの間隔。大きいほど次が先
  強調の色の点      そのテーマの記録のいちばん新しい日に通って、その前より間隔が伸びた（前より育った）。
                    はじめて評価が付いて通った概念も、ここに入る
  強調の色の細い輪  前の評価が again で、いちばん新しい日に again でなく、間隔は伸びていない（外れのあとに通った）
  太い輪            いちばん新しい評価から遡って、again の日が STUCK_DAYS 日以上続いている（足踏み）。
                    夜の仕込みが期日の問いを一手の形にする条件と同じ基準
  点線の小さな輪    評価が一つも無い（まだ測っていない）
  外れたことは色にしない

決まり（invariant）
  - 「前より」は、そのテーマの記録のいちばん新しい評価の日の、前と後で比べる。前に見せた日は覚えない
  - 同じ記録と同じ chains.json からは、同じ SVG が出る。SVG が前と同じテーマは PNG を書き直さない。
    SVG は PNG への変換が通ってから置く
  - 色は地、文字と線、強調の三つだけ（skill: night-run の figure-rules.md）
  - chains.json の概念の名前が記録に無ければ、何も書かずに終了コード1

chains.json の形
  {"B": [{"nodes": [["驚きの量", "B-09 驚きの量 I(x)＝log2(1/P(x))"], ...]},
         {"from": "エントロピー", "nodes": [["条件付きエントロピー", "B-13 ..."], ...]}]}
  テーマごとに列を二つまで。列は上から下へ積む順。nodes は [絵に出す短い呼び名, 記録の概念の名前]。
  from は、ほかの列のどの呼び名から分かれるか（一つ目の列には付けない）。
  ほかのテーマの概念を並べてよい（テーマEの列をテーマBの概念から始める、など）。
  積み順の無いテーマは、キーを書かない

使い方
  python3 tools/retention_map.py [A B ...]        prep/map/<テーマ>.svg と .png、prep/map/moved.txt を書く
      テーマを省くと、記録にあるテーマすべて。moved.txt は一行で、記録全体のいちばん新しい評価の日付と、
      その日に育った概念か外れのあとに通った概念のあるテーマの文字（例「2026-12-04 A B C」。無ければ日付だけ）。
      テーマを一部だけ指定しても、moved.txt は全部のテーマから書く
  共通の --out <ディレクトリ>、--events <ファイル>、--chains <ファイル> で置き場所を変えられる
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recall  # noqa: E402

import labels

ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, ACCENT = "#FBF8EF", "#1A1A1A", "#058CB8"
FONT = "Noto Sans CJK JP, Hiragino Sans, sans-serif"
STUCK_DAYS = 2
FULL_INTERVAL = 45  # この日数より先は、点の大きさを同じにする
W = 1200


@dataclass
class State:
    name: str
    kind: str  # unrated | stuck | grew | recovered | plain
    interval: int | None  # 次の期日までの日数。unrated は None


def worst_by_day(events: list[dict]) -> dict[str, dict[str, str]]:
    """概念ごとの、日ごとのいちばん悪い評価（recall.py の読み直しの決まりと同じ）。"""
    days: dict[str, dict[str, str]] = defaultdict(dict)
    for e in events:
        if e["r"] == "due":
            continue
        d = days[e["c"]]
        if e["d"] not in d or recall.SEVERITY[e["r"]] < recall.SEVERITY[d[e["d"]]]:
            d[e["d"]] = e["r"]
    return days


def classify(events: list[dict], theme: str) -> tuple[dict[str, State], date | None]:
    """そのテーマの概念の状態と、そのテーマの記録のいちばん新しい評価の日。"""
    mine = [e for e in events if e["c"].startswith(theme + "-")]
    now = recall.replay(mine)
    rated = [c.last_day for c in now.values() if c.last_day]
    if not rated:
        return {n: State(n, "unrated", None) for n in now}, None
    latest = max(rated)
    before = recall.replay([e for e in mine if e["d"] < latest.isoformat()])
    days = worst_by_day(mine)

    def interval(c: recall.Concept | None) -> int | None:
        return (c.due - c.last_day).days if c and c.last_day and c.due else None

    out = {}
    for name, c in now.items():
        iv, prev = interval(c), before.get(name)
        prev_iv = interval(prev)
        streak = 0
        for d in sorted(days.get(name, {}), reverse=True):
            if days[name][d] != "again":
                break
            streak += 1
        passed_latest = c.last_day == latest and c.last_rating != "again"
        if iv is None:
            kind = "unrated"
        elif streak >= STUCK_DAYS:
            kind = "stuck"
        elif passed_latest and (prev_iv is None or iv > prev_iv):
            kind = "grew"
        elif passed_latest and prev is not None and prev.last_rating == "again":
            kind = "recovered"
        else:
            kind = "plain"
        out[name] = State(name, kind, iv)
    return out, latest


def radius(interval: int) -> float:
    return 6 + 20 * min(1.0, math.log(1 + interval) / math.log(1 + FULL_INTERVAL))


def dot(x: float, y: float, s: State) -> str:
    if s.kind == "unrated":
        return f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 5"/>'
    if s.kind == "stuck":
        return f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{INK}" stroke-width="5"/>'
    assert s.interval is not None
    r = radius(s.interval)
    out = f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{ACCENT if s.kind == "grew" else INK}"/>'
    if s.kind == "recovered":
        out += f'<circle cx="{x}" cy="{y}" r="{r + 8:.1f}" fill="none" stroke="{ACCENT}" stroke-width="4"/>'
    return out


def text(x: float, y: float, s: str, size: int = 36, weight: str = "500", anchor: str = "start") -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="{INK}">{s}</text>'
    )


def theme_word(theme: str) -> str:
    """「テーマA」。学習者の言語の形で（tools/labels.py）。字と字の間を空ける言語では間を空ける。"""
    word = labels.label("curriculum", "theme")
    return f"{word} {theme}" if word.isascii() else f"{word}{theme}"


def theme_title(theme: str) -> str:
    """台帳の frontmatter の theme から。台帳が無ければ「テーマX」。"""
    p = ROOT / "prep" / f"{theme}.md"
    if p.exists():
        m = re.search(r"^theme: [A-Z] (.+)$", p.read_text(encoding="utf-8")[:400], re.M)
        if m:
            return f"{theme_word(theme)}　{m.group(1).strip()}"
    return theme_word(theme)


def lesson_order(theme: str, names: list[str]) -> dict[str, list[str]]:
    """回ごとの概念を、台帳の「復習」に並んだ順で。台帳に無い概念は名前の順で後ろに足す。"""
    order = {n: i for i, n in enumerate(recall.ledger_concepts())}
    by: dict[str, list[str]] = defaultdict(list)
    for n in sorted(names, key=lambda n: (order.get(n, len(order)), n)):
        by[n[:4]].append(n)
    return dict(sorted(by.items()))


def draw(theme: str, states: dict[str, State], latest: date | None, columns: list[dict], others: dict[str, State]) -> str:
    """一枚の SVG。columns は chains.json のそのテーマの列、others はほかのテーマの概念の状態。"""
    lookup = {**others, **states}
    o: list[str] = []
    o.append(text(60, 80, theme_title(theme)))
    o.append(text(60, 160, labels.label("map", "title"), 64, "bold"))
    if latest:
        o.append(text(W - 60, 160, labels.label("map", "until").format(month=latest.month, day=latest.day), 36, "500", "end"))
    y = 250
    if columns:
        o.append(text(60, y, labels.label("map", "stacking"), 40, "bold"))
        step, xs = 80, (100, 680)
        rows: dict[str, tuple[int, int]] = {}  # 呼び名 → (列, 行)
        top = y + 70
        for ci, col in enumerate(columns):
            start = rows[col["from"]][1] + 1 if col.get("from") else 0
            ys = [top + (start + k) * step for k in range(len(col["nodes"]))]
            if col.get("from"):
                fc, fr = rows[col["from"]]
                fy = top + fr * step
                fx = xs[fc] + 60 + 36 * len(col["from"]) + 20
                o.append(
                    f'<polyline points="{fx},{fy} {xs[ci]},{fy} {xs[ci]},{ys[-1]}" fill="none" stroke="{INK}" stroke-width="5"/>'
                )
            else:
                o.append(f'<line x1="{xs[ci]}" y1="{ys[0]}" x2="{xs[ci]}" y2="{ys[-1]}" stroke="{INK}" stroke-width="5"/>')
            for k, (label, name) in enumerate(col["nodes"]):
                rows[label] = (ci, start + k)
                o.append(f'<circle cx="{xs[ci]}" cy="{ys[k]}" r="30" fill="{PAPER}"/>')
                o.append(dot(xs[ci], ys[k], lookup[name]))
                o.append(text(xs[ci] + 50, ys[k] + 13, label))
        y = top + (max(r for _, r in rows.values()) + 1) * step + 80
    o.append(text(60, y, labels.label("map", "by_lesson"), 40, "bold"))
    by = lesson_order(theme, list(states))
    lessons = list(by)
    half = math.ceil(len(lessons) / 2)
    g0, gs = y + 80, 62
    widest = max((len(v) for v in by.values()), default=1)
    gap = min(72, 360 // max(1, widest - 1)) if widest > 1 else 72  # 右の列の最後の点が幅の中に収まるように
    for i, les in enumerate(lessons):
        col, row = divmod(i, half)
        x0, yy = (60 if col == 0 else 640), g0 + row * gs
        o.append(text(x0, yy + 13, les[2:]))
        for k, n in enumerate(by[les]):
            o.append(dot(x0 + 110 + k * gap, yy, states[n]))
    ly = g0 + half * gs + 30
    legend = [
        (f'<circle cx="80" cy="{{y}}" r="8" fill="{INK}"/><circle cx="130" cy="{{y}}" r="26" fill="{INK}"/>', 175, labels.label("map", "legend_size")),
        (f'<circle cx="680" cy="{{y}}" r="20" fill="{ACCENT}"/>', 720, labels.label("map", "legend_grown")),
        (f'<circle cx="105" cy="{{y}}" r="17" fill="none" stroke="{INK}" stroke-width="5"/>', 175, labels.label("map", "legend_stuck")),
        (
            f'<circle cx="680" cy="{{y}}" r="11" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 5"/>',
            720,
            labels.label("map", "legend_unrated"),
        ),
        (
            f'<circle cx="105" cy="{{y}}" r="11" fill="{INK}"/>'
            f'<circle cx="105" cy="{{y}}" r="19" fill="none" stroke="{ACCENT}" stroke-width="4"/>',
            175,
            labels.label("map", "legend_recovered"),
        ),
    ]
    for k, (mark, tx, label) in enumerate(legend):
        yy = ly + (k // 2) * 80
        o.append(mark.format(y=yy))
        o.append(text(tx, yy + 13, label))
    h = ly + 2 * 80 + 90
    head = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
    return "\n".join([head, f'<rect width="{W}" height="{h}" fill="{PAPER}"/>', *o, "</svg>", ""])


def check_chains(chains: dict, known: set[str]) -> list[str]:
    errs = []
    for theme, cols in chains.items():
        if len(cols) > 2:
            errs.append(f"{theme}　列は二つまで（いま {len(cols)}）")
        labels: set[str] = set()
        for k, col in enumerate(cols):
            if k == 0 and col.get("from"):
                errs.append(f"{theme}　一つ目の列に from は付けない")
            if col.get("from") and col["from"] not in labels:
                errs.append(f"{theme}　from の呼び名が前の列に無い　{col['from']}")
            for label, name in col["nodes"]:
                labels.add(label)
                if name not in known:
                    errs.append(f"{theme}　記録に無い概念　{name}")
    return errs


def to_png(svg: Path, png: Path) -> str:
    """SVG を PNG に。rsvg-convert、無ければ cairosvg。Pillow があれば16色に減らす。使った道具を返す。"""
    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        subprocess.run([rsvg, "-o", str(png), str(svg)], check=True)
        tool = "rsvg-convert"
    else:
        import cairosvg

        cairosvg.svg2png(url=str(svg), write_to=str(png))
        tool = "cairosvg"
    try:
        from PIL import Image
    except ImportError:
        return tool
    Image.open(png).convert("RGB").quantize(16).save(png, optimize=True)
    return tool + "、16色"


def main() -> int:
    ap = argparse.ArgumentParser(description="定着の地図を、出来事の記録から描く。")
    ap.add_argument("themes", nargs="*")
    ap.add_argument("--out", default=str(ROOT / "prep" / "map"))
    ap.add_argument("--events", default=str(recall.EVENTS))
    ap.add_argument("--chains", default=str(ROOT / "prep" / "map" / "chains.json"))
    args = ap.parse_args()
    events = recall.load_events(Path(args.events))
    known = {e["c"] for e in events}
    themes = args.themes or sorted({n[0] for n in known})
    cp = Path(args.chains)
    chains = json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else {}
    errs = check_chains(chains, known)
    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        print("何も書いていない", file=sys.stderr)
        return 1
    all_states = {t: classify(events, t) for t in sorted({n[0] for n in known})}
    unknown = [t for t in themes if t not in all_states]
    if unknown:
        print("記録に概念の無いテーマ　" + "、".join(unknown) + "（何も書いていない）", file=sys.stderr)
        return 1
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    newest = max((d for _, d in all_states.values() if d), default=None)
    moved = [
        t
        for t, (ss, d) in all_states.items()
        if d == newest and any(s.kind in ("grew", "recovered") for s in ss.values())
    ]
    for t in themes:
        states, latest = all_states[t]
        others = {n: s for u, (ss, _) in all_states.items() if u != t for n, s in ss.items()}
        svg = draw(t, states, latest, chains.get(t, []), others)
        sp, pp = out / f"{t}.svg", out / f"{t}.png"
        kinds = [s.kind for s in states.values()]
        count = "、".join(f"{k} {kinds.count(k)}" for k in ("grew", "recovered", "stuck", "unrated", "plain"))
        if sp.exists() and pp.exists() and sp.read_text(encoding="utf-8") == svg:
            print(f"{t}　前と同じ（書き直さない）　{count}")
            continue
        tmp = out / f"{t}.new.svg"
        tmp.write_text(svg, encoding="utf-8")
        tool = to_png(tmp, pp)  # 変換が通ってから SVG を置く（失敗した夜に、古い PNG が「前と同じ」で残らないように）
        tmp.replace(sp)
        print(f"{t}　{pp}（{tool}）　{count}")
    (out / "moved.txt").write_text(" ".join([newest.isoformat() if newest else "", *moved]).strip() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
