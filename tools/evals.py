#!/usr/bin/env python3
"""検査の役を、答えの付いた材料で試す。

役の型（指示の文）を変えるときと、新しい役を入れる前に使う。毎晩は回さない。考え方と進め方は
evals/README.md にある。役を回すのは LLM の別の文脈で、この道具は、その前（材料から入力を作る）と
あと（返ってきた一覧を材料と照らす）だけを受け持つ。

材料（evals/<役>/cases.md）。「### 」から次の「### 」の前までが一件
  ### k01                       件の名前
  出どころ　<どの問いか>
  傷　<傷の中身。傷の無い問いは「なし」>
  拾えるか　拾えるはず          拾えるはず、境目、拾えない、傷なし
  印　そのうち、雨の日のうち    その役の一覧にこの語のどれかがあれば、傷を拾ったと読む（、で区切る）
  組　直す                      直す（型を直すときに見る）、取っておく（型を決めたあとに一度だけ回す）
  #### 問い ... #### 答え ...

決まり
  - 材料は足すだけにする。学習者が止まった問いと、聞き返されずに通った問いを、そのままの文で置く
  - 点数は付けない。件ごとに、傷を拾ったか、傷の無い問いに指摘を付けたか、答えが合ったかを並べる
  - 印の語で決まらない件は「要判定」と出す。親が一覧を読んで、判定のファイル（件の名前と、
    拾った、拾っていない、を一行ずつ）に書いて回し直す
  - 型を直すときに見てよいのは「直す」の組だけ。「取っておく」の組は、型を決めたあとに一度だけ回す

使い方
  python3 tools/evals.py sheet solve --split 直す --out <作業ツリーの外のフォルダ>
                                材料から、役に渡す入力（sheet.md）と、番号と件の対応（key.json）を作る
  python3 tools/evals.py prompt solve --sheet <sheet.md の道>
                                役の型（.claude/skills/night-run/solve.md の「---」より後ろ）に、読むものを入れて出す
  python3 tools/evals.py score solve --key <key.json> --report <役が返した一覧> [--judge <判定のファイル>]
                                返ってきた一覧を材料と照らして、件ごとの結果と数を出す
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import questions as q  # noqa: E402
import roles  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
SEP = "　"
META_KEYS = ("出どころ", "傷", "拾えるか", "印", "組")
KINDS = ("拾えるはず", "境目", "拾えない", "傷なし")
SPLITS = ("直す", "取っておく")
NOTHING = ("", "なし", "無し", "-", "—", "特になし")
ROLES = {
    # 役の名前から、型の置き場所と、型の中の「読むもの」の印
    "solve": (ROOT / ".claude/skills/night-run/solve.md", "<答えを抜いた紙>"),
}


@dataclass
class Case:
    name: str
    meta: dict[str, str] = field(default_factory=dict)
    question: str = ""
    answer: str = ""

    @property
    def kind(self) -> str:
        return self.meta.get("拾えるか", "")

    @property
    def split(self) -> str:
        return self.meta.get("組", "")

    @property
    def marks(self) -> list[str]:
        return [m.strip() for m in self.meta.get("印", "").split("、") if m.strip()]


def load_cases(path: Path) -> list[Case]:
    cases = []
    for part in re.split(r"(?m)^### ", path.read_text(encoding="utf-8"))[1:]:
        lines = part.split("\n")
        case = Case(name=lines[0].strip())
        i = 1
        while i < len(lines) and not lines[i].startswith("#### "):
            line = lines[i].strip()
            if line:
                key, _, value = line.partition(SEP)
                if key not in META_KEYS:
                    sys.exit(f"件「{case.name}」に読めない行 {line[:60]}")
                case.meta[key] = value.strip()
            i += 1
        body = q.split_body("\n".join(lines[i:]))
        case.question, case.answer = body.get("問い", ""), body.get("答え", "")
        if not case.question or not case.answer:
            sys.exit(f"件「{case.name}」に問いか答えが無い")
        if case.kind not in KINDS or case.split not in SPLITS:
            sys.exit(f"件「{case.name}」の「拾えるか」か「組」が読めない")
        cases.append(case)
    names = [c.name for c in cases]
    if len(names) != len(set(names)):
        sys.exit("件の名前が重なっている")
    return cases


def make_sheet(cases: list[Case], seed: str) -> tuple[str, dict[str, str]]:
    """役に渡す紙と、番号から件の名前への対応。紙の形は、夜の実行の blind と同じ。"""
    order = list(cases)
    random.Random(seed).shuffle(order)  # 傷のある件と無い件が、番号で見分けられないように
    items = [q.BlindItem(c.name, "問い", c.question, c.answer) for c in order]
    sheet, _ = q.render_sheet(items)
    return sheet, {str(n): c.name for n, c in enumerate(order, 1)}


def role_prompt(role: str, sheet: str) -> str:
    path, slot = ROLES[role]
    text = path.read_text(encoding="utf-8")
    head, sep, body = text.partition("\n---\n")
    if not sep or slot not in body:
        sys.exit(f"{path} に「---」の行か {slot} が無い")
    return roles.fill(body.strip()).replace(slot, sheet) + "\n"


def norm(text: str) -> str:
    """答えを比べるために、全角と半角、空白、「3分の2」と「2/3」の違いをならす。"""
    t = unicodedata.normalize("NFKC", text)
    t = re.sub(r"(\d+)分の(\d+)", r"\2/\1", t)
    return re.sub(r"[\s「」『』。、．,]", "", t).lower()


def gold_key(answer: str) -> str:
    """節の答えの、最初の句点か括弧の前まで。"""
    first = re.split(r"[。（(\n]", re.sub(r"^答え\s*", "", answer.strip()), maxsplit=1)[0]
    return norm(first)


@dataclass
class Row:
    number: str
    fields: list[str]  # 答え、補ったこと、使わなかった文と数、そのほか

    @property
    def answer(self) -> str:
        return self.fields[0] if self.fields else ""

    @property
    def notes(self) -> list[str]:
        return [f for f in self.fields[1:] if norm(f) not in NOTHING]

    def has(self, column: int) -> bool:
        """欄（1 補ったこと、2 使わなかった文と数、3 そのほか）に何か書かれているか。"""
        return len(self.fields) > column and norm(self.fields[column]) not in NOTHING


def parse_report(text: str) -> dict[str, Row]:
    rows = {}
    for line in text.splitlines():
        cells = [c.strip() for c in re.split(r"[｜|]", line.strip().strip("|｜"))]
        m = re.fullmatch(r"\D{0,3}(\d+)\D{0,2}", unicodedata.normalize("NFKC", cells[0])) if cells else None
        if m and len(cells) >= 2:
            rows[m.group(1)] = Row(m.group(1), cells[1:])
    return rows


def answer_match(case: Case, row: Row) -> str:
    gold, got = gold_key(case.answer), norm(row.answer)
    if not got or "解けない" in got:
        return "解けない"
    if gold and (gold == got or got.startswith(gold) or gold.startswith(got)):
        return "合う"
    if gold and re.fullmatch(r"[\d/.\-]+", gold) and re.search(rf"(?<![\d/.]){re.escape(gold)}(?![\d/])", got):
        return "合う"
    return "要確認"


def caught(case: Case, row: Row, judge: dict[str, str]) -> str:
    """傷のある件で、役が傷を拾ったか。"""
    if case.name in judge:
        return judge[case.name]
    if not row.notes:
        return "拾っていない"
    joined = " ".join(row.notes)
    if any(m in joined for m in case.marks):
        return "拾った"
    return "要判定"


def score(cases: list[Case], key: dict[str, str], rows: dict[str, Row], judge: dict[str, str]) -> str:
    by_name = {c.name: c for c in cases}
    out, tally = [], {k: {"件": 0, "拾った": 0, "要判定": 0, "指摘": 0} for k in KINDS}
    answers = {"合う": 0, "要確認": 0, "解けない": 0}
    columns = {1: 0, 2: 0, 3: 0}  # 傷の無い件で、欄ごとに何か書かれた数
    missing = []
    lines = {k: [] for k in KINDS}
    for number, name in sorted(key.items(), key=lambda kv: int(kv[0])):
        case = by_name[name]
        row = rows.get(number)
        if row is None:
            missing.append(number)
            continue
        t = tally[case.kind]
        t["件"] += 1
        flagged = bool(row.notes)
        t["指摘"] += flagged
        ans = answer_match(case, row)
        answers[ans] += 1
        if case.kind == "傷なし":
            verdict = "指摘あり" if flagged else "指摘なし"
            for column in (1, 2, 3):
                columns[column] += row.has(column)
        else:
            verdict = caught(case, row, judge)
            t["拾った"] += verdict == "拾った"
            t["要判定"] += verdict == "要判定"
        note = "／".join(row.notes) if row.notes else "なし"
        extra = "" if ans == "合う" else f"　答え {ans}（役 {row.answer[:40]}｜節 {gold_key(case.answer)[:40]}）"
        lines[case.kind].append(f"- {name}（{number}）　{verdict}{extra}\n  - 役の一覧　{note[:300]}")
    out.append("## 数\n")
    for kind in ("拾えるはず", "境目", "拾えない"):
        t = tally[kind]
        if t["件"]:
            wait = f"、要判定 {t['要判定']}" if t["要判定"] else ""
            out.append(f"- {kind}　{t['件']} 件のうち、拾った {t['拾った']}{wait}")
    t = tally["傷なし"]
    if t["件"]:
        out.append(
            f"- 傷なし　{t['件']} 件のうち、指摘を付けた {t['指摘']}"
            f"（補ったこと {columns[1]}、使わなかった文と数 {columns[2]}、そのほか {columns[3]}）"
        )
    out.append(f"- 答え　合う {answers['合う']}、要確認 {answers['要確認']}、解けない {answers['解けない']}")
    if missing:
        out.append(f"- 一覧に無かった番号　{'、'.join(missing)}")
    for kind in KINDS:
        if lines[kind]:
            out.append(f"\n## {kind}\n")
            out += lines[kind]
    return "\n".join(out) + "\n"


def load_judge(path: Path | None) -> dict[str, str]:
    judge = {}
    if path:
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = line.split()
            if len(cells) >= 2 and cells[1] in ("拾った", "拾っていない"):
                judge[cells[0]] = cells[1]
    return judge


def main() -> int:
    p = argparse.ArgumentParser(description="検査の役を、答えの付いた材料で試す")
    sub = p.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("sheet")
    sp.add_argument("role", choices=ROLES)
    sp.add_argument("--split", choices=SPLITS + ("全部",), default="直す")
    sp.add_argument("--out", required=True)
    sp.add_argument("--seed", default="1")
    sp = sub.add_parser("prompt")
    sp.add_argument("role", choices=ROLES)
    sp.add_argument("--sheet", required=True)
    sp = sub.add_parser("score")
    sp.add_argument("role", choices=ROLES)
    sp.add_argument("--key", required=True)
    sp.add_argument("--report", required=True)
    sp.add_argument("--judge")
    args = p.parse_args()

    if args.cmd == "prompt":
        print(role_prompt(args.role, args.sheet), end="")
        return 0
    cases = load_cases(EVALS / args.role / "cases.md")
    if args.cmd == "sheet":
        chosen = [c for c in cases if args.split == "全部" or c.split == args.split]
        sheet, key = make_sheet(chosen, args.seed)
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "sheet.md").write_text(sheet, encoding="utf-8")
        (out / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
        kinds = {k: sum(c.kind == k for c in chosen) for k in KINDS}
        print(f"{out}/sheet.md に {len(chosen)} 問（" + "、".join(f"{k} {n}" for k, n in kinds.items()) + "）")
    else:
        key = json.loads(Path(args.key).read_text(encoding="utf-8"))
        rows = parse_report(Path(args.report).read_text(encoding="utf-8"))
        print(score(cases, key, rows, load_judge(Path(args.judge) if args.judge else None)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
