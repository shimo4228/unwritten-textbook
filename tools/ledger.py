#!/usr/bin/env python3
"""台帳（prep/<テーマ>.md）を、全部を読まずに引き、軽くする。

台帳は夜の実行が書き足すので、そのままでは読む量が大きくなりすぎる。
この道具は、見出しと箇条の頭だけを出し（outline）、済んだ分を prep/archive/<テーマ>.md へ
文面を変えずに移す（archive）。復習の履歴は台帳に無い。出来事の記録 prep/recall.jsonl が持ち、
tools/recall.py history で引く（2026-12-05 より前の履歴の文面は archive の「## 履歴」にある）。

使い方
  python3 tools/ledger.py outline <テーマ> [--section <節の名前>]
      見出し（## ### ####）と箇条（行頭が「- 」）を、行番号、バイト数、行の頭で出す。
      字下げした行は出さず、上の箇条の末尾に行数とバイト数だけを添える。
      --section 復習 のように付けると、その「## 」の節だけ
  python3 tools/ledger.py archive [<テーマ> ...] [--check]
      次の二つを台帳から prep/archive/<テーマ>.md へ移す。テーマを省くと、ある台帳すべて
        a 「## 申し送りの索引」の「### 」の小節のうち、見出しに「済んだ」か「すでに過ぎた」を含むものの中身
        b 「## 弱点」の「### 通ったもの」の中身
      見出しを残し、中身の代わりに「（prep/archive/<テーマ>.md へ移した）」の一行を置く。
      --check は何も書かず、移すはずの量だけを出す
  共通の --prep <ディレクトリ> で台帳の置き場所を変えられる（試しの写しで回すとき）。
  --date 2026-11-29 で移した日付の小見出しの日付を変えられる（既定は日本時間の今日）

決まり（invariant）。archive は書く前に確かめ、一つでも破れていたら何も書かずに終了コード1
  - 台帳の「## 復習」から拾える概念の名前（tools/recall.py の ledger_concepts() と同じ拾い方）が、前と後で同じ
  - 台帳から消えた行は、すべて archive に同じ文字のまま入る
  - 「## 地図」「### 出題の側」「### 理解の側」と、申し送りのうち移さない小節は一字も変わらない
  - archive にもとからあった行は、すべて残る
  - 何度回しても壊れない。移すものが無ければ何も変えない
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

import settings

ROOT = Path(__file__).resolve().parent.parent
THEMES = tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # テーマは増える。台帳の無い文字は読み飛ばす
FORM = "　通ったとする形"
ARCHIVE_HEAD = """# テーマ{t} 台帳の古い分

台帳 prep/{t}.md から外した古い分を、文面を変えずに置く（tools/ledger.py archive が移す）。
普段の実行では読まない。弱点の分析や、古い経過を確かめるときに読む。

## 済んだ申し送り

## 通ったもの
"""


def placeholder(t: str) -> str:
    return f"（prep/archive/{t}.md へ移した）"


# ---------- 台帳を読む ----------


def sections(lines: list[str]) -> list[tuple[str, int, int]]:
    """「## 」の節を (名前, 見出しの行, 終わりの行の次) で返す。"""
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")]
    return [(lines[h][3:].strip(), h, (heads[k + 1] if k + 1 < len(heads) else len(lines))) for k, h in enumerate(heads)]


def section(lines: list[str], name: str) -> tuple[int, int] | None:
    for n, a, b in sections(lines):
        if n == name:
            return a, b
    return None


def subsections(lines: list[str], a: int, b: int) -> list[tuple[str, int, int]]:
    """節 [a, b) の中の「### 」の小節を (見出しの文, 見出しの行, 終わりの行の次) で返す。"""
    heads = [i for i in range(a + 1, b) if lines[i].startswith("### ")]
    return [(lines[h][4:], h, (heads[k + 1] if k + 1 < len(heads) else b)) for k, h in enumerate(heads)]


def concepts(lines: list[str]) -> list[str]:
    """「## 復習」の概念の名前。拾い方は recall.py と同じ。"""
    out: list[str] = []
    if "## 復習" not in lines:
        return out
    lesson = None
    for l in lines[lines.index("## 復習") :]:
        m = re.match(r"### ([A-Z]-\d\d)", l)
        if m:
            lesson = m.group(1)
        elif l.startswith("- ") and FORM in l and lesson:
            out.append(f"{lesson} {l[2:].split(FORM)[0]}")
    return out


def read(p: Path) -> list[str]:
    return p.read_text(encoding="utf-8").split("\n")


def write(p: Path, lines: list[str]) -> None:
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text("\n".join(lines), encoding="utf-8")
    tmp.replace(p)


def ledgers(prep: Path, wanted: list[str]) -> list[str]:
    ts = wanted or [t for t in THEMES if (prep / f"{t}.md").exists()]
    for t in ts:
        if t not in THEMES or not (prep / f"{t}.md").exists():
            sys.exit(f"{prep / (t + '.md')} が無い")
    return ts


# ---------- outline ----------


def cmd_outline(args: argparse.Namespace) -> int:
    lines = read(Path(args.prep) / f"{args.theme}.md")
    a, b = 0, len(lines)
    if args.section:
        s = section(lines, args.section)
        if not s:
            sys.exit(f"「## {args.section}」の節が無い。ある節は " + "、".join(n for n, _, _ in sections(lines)))
        a, b = s
    in_review = False
    i = a
    while i < b:
        l = lines[i]
        if l.startswith("## "):
            in_review = l == "## 復習"
        if l.startswith(("## ", "### ", "#### ")) or l.startswith("- "):
            head = l
            if in_review and l.startswith("- ") and FORM in l:
                head = l.split(FORM)[0]
            head = head[:40] + ("…" if len(head) > 40 else "")
            j, n, size = i + 1, 0, 0
            if l.startswith("- "):
                while j < b and lines[j].startswith("  "):
                    n += 1
                    size += len(lines[j].encode("utf-8"))
                    j += 1
            extra = f"　［字下げ{n}行 {size}B］" if n else ""
            print(f"{i + 1}\t{len(l.encode('utf-8'))}\t{head}{extra}")
            i = j if n else i + 1
        else:
            i += 1
    return 0


# ---------- archive ----------


def block_content(lines: list[str], h: int, e: int, ph: str) -> list[str]:
    """小節の中身から置き換えの一行を除き、前後の空行を落としたもの。"""
    body = [l for l in lines[h + 1 : e] if l != ph]
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    return body


def plan(t: str, lines: list[str]) -> tuple[list, list]:
    """移すものを決める。(小節の移しもの, 守る範囲)"""
    ph = placeholder(t)
    blocks = []  # (区分, 見出しの文, 見出しの行, 終わりの行の次, 中身)
    guard = []  # 一字も変えない範囲 (名前, a, b)
    s = section(lines, "地図")
    if s:
        guard.append(("## 地図", *s))
    s = section(lines, "申し送りの索引")
    if s:
        for head, h, e in subsections(lines, *s):
            if "済んだ" in head or "すでに過ぎた" in head:
                body = block_content(lines, h, e, ph)
                if body:
                    blocks.append(("済んだ申し送り", head, h, e, body))
            else:
                guard.append(("申し送りの索引／### " + head, h, e))
    s = section(lines, "弱点")
    if s:
        for head, h, e in subsections(lines, *s):
            if head == "通ったもの":
                body = block_content(lines, h, e, ph)
                if body:
                    blocks.append(("通ったもの", head, h, e, body))
            elif head in ("出題の側", "理解の側"):
                guard.append(("弱点／### " + head, h, e))
    return blocks, guard


def apply(t: str, lines: list[str], arch: list[str], blocks, day: str) -> tuple[list[str], list[str]]:
    ph = placeholder(t)
    new = list(lines)
    for _, _, h, e, _ in sorted(blocks, key=lambda b: -b[2]):
        new[h + 1 : e] = ["", ph, ""]
    arch = list(arch)

    def end_of(name: str) -> int:
        a, b = section(arch, name)
        while b - 1 > a and not arch[b - 1].strip():
            b -= 1
        return b

    for kind in ("済んだ申し送り", "通ったもの"):
        add = []
        for k, head, _, _, body in blocks:
            if k == kind:
                add += ["", f"### {day} に移した分　{head}", ""] + body
        if add:
            b = end_of(kind)
            arch[b:b] = add + ([""] if b < len(arch) else [])
    while arch and not arch[-1].strip():
        arch.pop()
    arch.append("")
    return new, arch


def verify(old: list[str], new: list[str], arch_old: list[str], arch_new: list[str], guard) -> list[str]:
    errs = []
    if concepts(old) != concepts(new):
        errs.append("「## 復習」の概念の名前の一覧が変わった")
    added = Counter(arch_new) - Counter(arch_old)
    if Counter(arch_old) - Counter(arch_new):
        errs.append("archive にもとからあった行が消えた")
    gone = Counter(old) - Counter(new)
    for l, n in gone.items():
        if l.strip() and added[l] < n:
            errs.append(f"消えた行が archive に無い　{l[:30]}")
    for name, a, b in guard:
        if guard_ranges(new).get(name) != old[a:b]:
            errs.append(f"「{name}」が変わった")
    return errs


def guard_ranges(lines: list[str]) -> dict[str, list[str]]:
    """一字も変えない範囲を、名前から中身へ。"""
    out = {}
    s = section(lines, "地図")
    if s:
        out["## 地図"] = lines[s[0] : s[1]]
    for parent in ("申し送りの索引", "弱点"):
        s = section(lines, parent)
        if s:
            for head, h, e in subsections(lines, *s):
                out[f"{parent}／### {head}"] = lines[h:e]
    return out


def cmd_archive(args: argparse.Namespace) -> int:
    prep = Path(args.prep)
    day = args.date or settings.today().isoformat()
    outs, failed = [], False
    for t in ledgers(prep, args.themes):
        lp, ap = prep / f"{t}.md", prep / "archive" / f"{t}.md"
        old = read(lp)
        arch_old = read(ap) if ap.exists() else ARCHIVE_HEAD.format(t=t).split("\n")
        for need in ("済んだ申し送り", "通ったもの"):
            if not section(arch_old, need):
                sys.exit(f"{ap} に「## {need}」が無い")
        blocks, guard = plan(t, old)
        new, arch_new = apply(t, old, arch_old, blocks, day)
        nb = lambda ls: len("\n".join(ls).encode("utf-8"))
        print(f"== {t}　台帳 {nb(old)}B → {nb(new)}B")
        for k, head, _, _, body in blocks:
            print(f"  {k}　{head}　{len(body)}行 {nb(body)}B")
        if not blocks:
            print("  移すものは無い")
            continue
        errs = verify(old, new, arch_old, arch_new, guard)
        if errs:
            failed = True
            for e in errs:
                print(f"  決まりが破れた　{e}", file=sys.stderr)
            continue
        outs.append((lp, new, ap, arch_new))
    if failed:
        print("書き込みを取りやめた", file=sys.stderr)
        return 1
    if args.check:
        print("（--check なので何も書いていない）")
        return 0
    for lp, new, ap, arch_new in outs:
        ap.parent.mkdir(exist_ok=True)
        write(ap, arch_new)
        write(lp, new)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="台帳を引き、軽くする")
    ap.add_argument("--prep", default=str(ROOT / "prep"), help="台帳の置き場所（既定は prep/）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("outline")
    o.add_argument("theme", choices=THEMES)
    o.add_argument("--section")
    o.set_defaults(func=cmd_outline)
    a = sub.add_parser("archive")
    a.add_argument("themes", nargs="*")
    a.add_argument("--check", action="store_true")
    a.add_argument("--date")
    a.set_defaults(func=cmd_archive)
    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
