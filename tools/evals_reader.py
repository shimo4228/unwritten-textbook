#!/usr/bin/env python3
"""何も知らない読み手（skill: night-run の cold-read.md）を、材料で試す。

考え方と進め方は evals/README.md にある。解く役の試し（tools/evals.py）とは材料の形が違う。
読み手の一件は、一つの文書（届けた回の本文か、問いを並べた文書）と、その中で学習者が止まった言葉。

材料（evals/cold-read/cases.md）。「### 」から次の「### 」の前までが一件
  ### d01                       件の名前
  文書　lessons/E-04.md         読ませる文書（リポジトリの根からの道）
  出どころ　<止まった記録>
  組　直す                      直す、取っておく
  外す行　組の確率、組（色       prep/words.md の行のうち、この語のどれかを含む行を外して渡す（、で区切る）
  - 組の驚き｜拾えるはず｜学習者「…」      止まった言葉｜拾えるはず か 境目｜記録

決まり
  - 読み手には prep/words.md も渡る。その件で学習者が止まった言葉の行は外して渡す。一覧に
    もう載っている言葉を拾えるのは当たり前で、試すのは、一覧に載る前に拾えたかどうか
  - 点数は付けない。止まった言葉ごとに拾ったかと、ほかに挙げた指摘を並べる
  - 拾ったと読むのは、指摘の「その言葉や文」の欄に、止まった言葉が入っているとき。
    ほかの欄にだけあるときは「要判定」と出す

使い方
  python3 tools/evals_reader.py sheet --split 直す --out <作業ツリーの外のフォルダ>
        件ごとに、外した一覧（<件>/words.md）と、役に渡す文（<件>/prompt.txt）を作る
  python3 tools/evals_reader.py score --case d01 --report <役が返した一覧> [--words <件>/words.md]
        返ってきた一覧を材料と照らす
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import roles  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "evals/cold-read/cases.md"
TYPE = ROOT / ".claude/skills/night-run/cold-read.md"
WORDS = ROOT / "prep/words.md"
SEP = "　"
SPLITS = ("直す", "取っておく")
KINDS = ("拾えるはず", "境目")


@dataclass
class Case:
    name: str
    doc: str = ""
    split: str = ""
    drop: list[str] = field(default_factory=list)
    targets: list[tuple[str, str, str]] = field(default_factory=list)  # 言葉、拾えるか、記録


def load_cases(path: Path = CASES) -> list[Case]:
    cases = []
    for part in re.split(r"(?m)^### ", path.read_text(encoding="utf-8"))[1:]:
        lines = part.split("\n")
        case = Case(lines[0].strip())
        for line in lines[1:]:
            if line.startswith("- "):
                cells = [c.strip() for c in line[2:].split("｜")]
                if len(cells) < 2 or cells[1] not in KINDS:
                    sys.exit(f"件「{case.name}」の行が読めない　{line}")
                case.targets.append((cells[0], cells[1], cells[2] if len(cells) > 2 else ""))
            elif SEP in line:
                key, value = line.split(SEP, 1)
                if key == "文書":
                    case.doc = value.strip()
                elif key == "組":
                    case.split = value.strip()
                elif key == "外す行":
                    case.drop = [w.strip() for w in value.split("、") if w.strip()]
        if not case.doc or case.split not in SPLITS:
            sys.exit(f"件「{case.name}」の「文書」か「組」が読めない")
        cases.append(case)
    return cases


def held_out(words_text: str, drop: list[str]) -> str:
    """止まった言葉の行を外した一覧。表の行だけを外し、ほかの行はそのまま残す。"""
    kept = []
    for line in words_text.splitlines():
        first = line.strip().strip("|").split("|")[0] if line.startswith("|") else ""
        if first and any(w in first for w in drop):
            continue
        kept.append(line)
    return "\n".join(kept) + "\n"


def role_prompt(doc: Path, words: Path) -> str:
    text = TYPE.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip() + "\n"
    if "<読むもの>" not in text or "- prep/words.md" not in text:
        sys.exit("型の中に「<読むもの>」か「- prep/words.md」が無い")
    return roles.fill(text).replace("<読むもの>", str(doc)).replace("- prep/words.md", f"- {words}")


def listed_words(words_text: str) -> list[str]:
    out = []
    for line in words_text.splitlines():
        if line.startswith("|") and not line.startswith(("| 使わない", "|---")):
            first = line.strip().strip("|").split("|")[0]
            out += [re.sub(r"（.*?）", "", w).strip().lstrip("〜を") for w in first.split("、")]
    return [w for w in out if len(w) >= 2]


def parse_report(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in re.split(r"｜", line.strip().strip("|｜"))]
        if len(cells) >= 3 and re.match(r"^\d", cells[0]):
            rows.append(cells)
    return rows


def score(case: Case, rows: list[list[str]], listed: list[str]) -> str:
    out = [f"## {case.name}　{case.doc}", ""]
    used = set()
    for word, kind, _ in case.targets:
        quoted = [i for i, r in enumerate(rows) if word in r[1]]
        elsewhere = [i for i, r in enumerate(rows) if i not in quoted and any(word in c for c in r[2:])]
        verdict = "拾った" if quoted else ("要判定" if elsewhere else "拾っていない")
        out.append(f"- {word}（{kind}）　{verdict}")
        for i in quoted + elsewhere:
            used.add(i)
            out.append(f"  - {'｜'.join(rows[i])}")
    rest = [r for i, r in enumerate(rows) if i not in used]
    known = [r for r in rest if any(w in r[1] for w in listed)]
    other = [r for r in rest if r not in known]
    out += ["", f"指摘　全部で {len(rows)}。止まった言葉 {len(used)}、一覧にある言葉 {len(known)}、そのほか {len(other)}", ""]
    if known:
        out.append("一覧にある言葉")
        out += [f"- {'｜'.join(r)}" for r in known]
        out.append("")
    if other:
        out.append("そのほか（学習者は止まっていない。採るかどうかを読む）")
        out += [f"- {'｜'.join(r)}" for r in other]
    return "\n".join(out) + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description="何も知らない読み手を、材料で試す")
    sub = p.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("sheet")
    sp.add_argument("--split", choices=SPLITS + ("全部",), default="直す")
    sp.add_argument("--out", required=True)
    sp = sub.add_parser("score")
    sp.add_argument("--case", required=True)
    sp.add_argument("--report", required=True)
    sp.add_argument("--words")
    args = p.parse_args()

    cases = load_cases()
    if args.cmd == "sheet":
        words_text = WORDS.read_text(encoding="utf-8")
        for case in cases:
            if args.split not in ("全部", case.split):
                continue
            doc = ROOT / case.doc
            if not doc.exists():
                sys.exit(f"件「{case.name}」の文書が無い　{case.doc}")
            folder = Path(args.out) / case.name
            folder.mkdir(parents=True, exist_ok=True)
            words = held_out(words_text, case.drop)
            (folder / "words.md").write_text(words, encoding="utf-8")
            (folder / "prompt.txt").write_text(role_prompt(doc, folder / "words.md"), encoding="utf-8")
            dropped = len(words_text.splitlines()) - len(words.splitlines())
            print(f"{case.name}　{case.doc}　止まった言葉 {len(case.targets)}、外した行 {dropped}　{folder}/prompt.txt")
        return 0
    case = next((c for c in cases if c.name == args.case), None)
    if case is None:
        sys.exit(f"件「{args.case}」が無い")
    words_text = Path(args.words).read_text(encoding="utf-8") if args.words else ""
    rows = parse_report(Path(args.report).read_text(encoding="utf-8"))
    print(score(case, rows, listed_words(words_text)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
