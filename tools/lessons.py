#!/usr/bin/env python3
"""教案の下書きから、解く役に渡す紙を作る。

仕込みの5（.claude/skills/night-run/prep.md）で使う。解く役は答えを知らずに受けるので、
下書きから「今日の引っかかり」「答え合わせ」「参考文献」の節を抜く。残るのは、見出し、
本文と前置きと小問、テーマをまたぐ一問。図の指示（「（図 fig1）」「（画像 eq1）」）は、その回のフォルダに
ファイルがあれば、ファイルの道を添える（抜いた節にしか出ない図は、道も出ない）。

使い方
  python3 tools/lessons.py blind prep/F-04.md --out <作業ツリーの外のフォルダ>
                                sheet.md を書き、小問の数と、またぐ一問があるかを出す
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import labels

DRAFT_HEAD = "## 下書き"
# 学習者に届く見出しは、学習者の言語の形でも読む（tools/labels.py）。
DROP = tuple(f for key in ("snag", "answer_check", "references") for f in labels.forms("delivered", key))
SUB_QUESTION = tuple("**" + f.split("<")[0].strip() for f in labels.forms("delivered", "sub_question"))
CROSS = tuple("## " + f for f in labels.forms("delivered", "cross_theme_question"))
FIGURE = re.compile(r"（(図|画像) ([A-Za-z0-9_-]+)）")
EXTS = (".png", ".svg")


def draft_of(text: str) -> list[str]:
    """教案の「## 下書き」より後ろで、最初の「# 」の行からファイルの終わりまで。"""
    lines = text.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == DRAFT_HEAD)
    except StopIteration:
        raise SystemExit("「## 下書き」の節がありません")
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("# "):
            return lines[i:]
    raise SystemExit("下書きに「# 」で始まる見出しがありません")


def strip_answers(draft: list[str]) -> list[str]:
    """「## 」の節のうち、答えを知らない人に見せないものを抜く。"""
    kept: list[str] = []
    dropping = False
    for line in draft:
        if line.startswith("## "):
            dropping = line[3:].strip().startswith(DROP)
        if not dropping:
            kept.append(line)
    while kept and not kept[-1].strip():
        kept.pop()
    return kept


def with_figures(lines: list[str], folder: Path) -> list[str]:
    def swap(m: re.Match) -> str:
        for ext in EXTS:
            path = folder / (m.group(2) + ext)
            if path.exists():
                return f"（{m.group(1)} {m.group(2)}　{path}）"
        return m.group(0)

    return [FIGURE.sub(swap, line) for line in lines]


def blind(plan: Path, out: Path) -> tuple[int, bool]:
    kept = strip_answers(draft_of(plan.read_text(encoding="utf-8")))
    kept = with_figures(kept, (plan.parent / plan.stem).resolve())
    out.mkdir(parents=True, exist_ok=True)
    (out / "sheet.md").write_text("\n".join(kept) + "\n", encoding="utf-8")
    small = sum(1 for line in kept if line.startswith(SUB_QUESTION))
    cross = any(line.startswith(CROSS) for line in kept)
    return small, cross


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("blind")
    sp.add_argument("plan", type=Path)
    sp.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    small, cross = blind(args.plan, args.out)
    print(f"{args.out / 'sheet.md'}　小問 {small}、テーマをまたぐ一問 {'あり' if cross else 'なし'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
