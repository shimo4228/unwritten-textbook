#!/usr/bin/env python3
"""公開用の写しを作る。

使い方（このリポジトリの根で）
    python3 tools/public_copy.py <写し先の作業ツリー>

伏せる名前と写し先の印は learner/public-copy-names.txt、外す行は
learner/public-copy-omit.txt から読む（書き方は examples/ のひな形）。下で NAMES と書くのは
伏せる名前の一覧、OMIT_FILE と書くのは外す行のファイル。

このリポジトリの CURRICULUM.md、lessons/*.md、notes/*.md を、名前を伏せて
写し先の同じ場所へ写す。写し先の lessons/ と notes/ の *.md は毎回まるごと
作り直す（元に無いファイルは消える）。figures/ と README.md は書き換えない。

invariant（どれかが破れたら exit 1 で、写し先を commit してはいけない）
- 写し先のどのファイルの中身にも、ファイル名にも、NAMES の左側の語が無い
  （figures/ の SVG と説明文、README.md も確かめる）
- OMIT_FILE のどの行も、元のどこかの行と一致して外されている。一致しない行が
  あるのは、外したはずの行が書き換えられた印なので、止めて人か LLM に見せる
- 元のファイルをすべて読み終えてから、写し先を書き換える（途中で読めない
  ファイルがあれば、写し先には触れない）

外す行の照合は、前後の空白、行頭の箇条の記号、名前の置き換えの有無を
無視する。だから OMIT_FILE には、このリポジトリの行でも写しの行でも書ける。

標準出力の最後に、前回の写しから中身が変わったファイルを一行ずつ出す。
呼び出した側は、その一覧のファイルだけを読んで、一覧に無い新しい名前と、
外すべき箇条が無いかを見る。そこはこのスクリプトには判断できない。
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
NAMES_FILE = SRC / "learner" / "public-copy-names.txt"
OMIT_FILE = SRC / "learner" / "public-copy-omit.txt"
DIRS = ("lessons", "notes")
SINGLE_FILES = ("CURRICULUM.md",)
TEXT_SUFFIXES = {".md", ".svg", ".txt"}
DEST_KEY = "写し先"
ARROW = "->"


def load_names(path: Path = NAMES_FILE) -> tuple[str, list[tuple[str, str]]]:
    """learner/public-copy-names.txt を読み、（写し先の印、伏せる名前の一覧）を返す。

    「写し先: <語>」の行が写し先の印で、写し先の origin の URL がその語を含むかを確かめる。
    「<名前> -> <置き換え>」の行が伏せる名前。書かれた順に置き換えるので、長い語を先に書く。
    # で始まる行と空行は読まない。
    """
    mark = ""
    names: list[tuple[str, str]] = []
    if not path.exists():
        return mark, names
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith(DEST_KEY):
            mark = line[len(DEST_KEY):].lstrip(":： 　").strip()
        elif ARROW in line:
            name, replacement = (part.strip() for part in line.split(ARROW, 1))
            if name:
                names.append((name, replacement))
    return mark, names


DEST_REMOTE_MARK, NAMES = load_names()


def replace_names(text: str) -> str:
    for name, replacement in NAMES:
        text = text.replace(name, replacement)
    return text


def omit_key(line: str) -> str:
    """外す行の照合に使う形。空白、行頭の箇条の記号、名前の置き換えの有無を無視する。"""
    return replace_names(line.strip().lstrip("-*").strip())


def load_omit() -> list[str]:
    if not OMIT_FILE.exists():
        return []
    lines = OMIT_FILE.read_text(encoding="utf-8").splitlines()
    return [line for line in lines if line.strip() and not line.startswith("#")]


def fail(messages: list[str]) -> int:
    print("止めました。写し先を commit しないでください")
    print("\n".join(messages))
    return 1


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    dest = Path(sys.argv[1]).resolve()
    remote = subprocess.run(
        ["git", "-C", str(dest), "remote", "get-url", "origin"],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    if not DEST_REMOTE_MARK or not NAMES:
        print(f"{NAMES_FILE.relative_to(SRC)} に「写し先: <リポジトリの名前>」の行と、伏せる名前の行が要ります")
        return 2
    if DEST_REMOTE_MARK not in remote:
        print(f"写し先が {DEST_REMOTE_MARK} の作業ツリーではありません: {dest}")
        return 2

    sources = [SRC / name for name in SINGLE_FILES]
    for d in DIRS:
        sources += sorted((SRC / d).glob("*.md"))
    if not list((SRC / "notes").glob("*.md")):
        print("元の notes/ にノートがありません。写し先には触れていません")
        return 2

    # 1. 元をすべて読み、写す中身を作る（ここでは写し先に触れない）
    omit_entries = load_omit()
    omit_keys = {omit_key(entry): entry for entry in omit_entries}
    matched: set[str] = set()
    outputs: dict[Path, str] = {}
    for src in sources:
        kept = []
        for line in src.read_text(encoding="utf-8").splitlines(keepends=True):
            key = omit_key(line)
            if key and key in omit_keys:
                matched.add(key)
            else:
                kept.append(line)
        outputs[src.relative_to(SRC)] = replace_names("".join(kept))

    unmatched = [entry for key, entry in omit_keys.items() if key not in matched]
    if unmatched:
        return fail(
            ["外す行が元に見つかりません。行が書き換えられた可能性があります。"
             "いまの行に合わせて learner/public-copy-omit.txt を直してください"]
            + [f"  {entry}" for entry in unmatched]
        )

    # 2. 写し先を書き換える
    changed: list[str] = []
    for d in DIRS:
        (dest / d).mkdir(exist_ok=True)
        for old in sorted((dest / d).glob("*.md")):
            if old.relative_to(dest) not in outputs:
                old.unlink()
                changed.append(f"{old.relative_to(dest)}（削除）")
    for rel, new in outputs.items():
        target = dest / rel
        old_text = target.read_text(encoding="utf-8") if target.exists() else None
        if old_text != new:
            target.write_text(new, encoding="utf-8")
            changed.append(str(rel))

    # 3. 写し先の全体に名前が残っていないかを確かめる
    leaks: list[str] = []
    for path in sorted(dest.rglob("*")):
        rel = path.relative_to(dest)
        if rel.parts[0] == ".git" or not path.is_file():
            continue
        for name, _ in NAMES:
            if name in str(rel):
                leaks.append(f"{rel}（ファイル名） {name}")
        if path.suffix not in TEXT_SUFFIXES:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for name, _ in NAMES:
                if name in line:
                    leaks.append(f"{rel}:{number} {name}")
    if leaks:
        return fail(["名前が残っています"] + leaks)

    print(f"写したファイル {len(outputs)}、外した行 {len(matched)}、名前の残り 0")
    print("変わったファイル")
    print("\n".join(changed) if changed else "（なし）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
