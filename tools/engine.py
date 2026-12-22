#!/usr/bin/env python3
"""本体（どの学習者でも同じファイル）を、リポジトリのあいだで写す。

使い方（このリポジトリの根で）
    python3 tools/engine.py list                 本体のファイルを一行ずつ出す
    python3 tools/engine.py check                本体に、学習者の名前や私的な語が残っていないかを確かめる
    python3 tools/engine.py export <写し先>      本体を、公開リポジトリの作業ツリーへ写す（版を出すとき）
    python3 tools/engine.py update [<公開の本体>] [--overwrite]
                                                 公開された本体の新しい版を、このリポジトリへ取り込む。
                                                 場所を書かなければ、公開リポジトリ（PUBLISHED）を一時の場所に clone して使う

本体のファイルは tools/engine_files.txt の一覧で決まる。一覧に無いファイル（学習者の設定
learner/ と CURRICULUM.md、記録 notes/ lessons/ prep/ logs/ docs/、evals/ の材料と結果）は、どちらの向きでも
読まれず、書かれず、消されない。

export の invariant（どれかが破れたら exit 1 で、写し先には触れない）
- 本体のどのファイルの中身にも、ファイル名にも、伏せる語が無い。伏せる語は、
  learner/public-copy-names.txt の名前（「名前 -> 置き換え」の左側）と、
  learner/release-deny.txt の行（一行に一語。# で始まる行は読まない）
- 一覧が、学習者の設定と記録の場所（PRIVATE_PREFIXES）を一つも含まない
- VERSION の版が、CHANGELOG.md に「## <版>」の見出しとして書かれている
- 写し先は git の作業ツリーで、origin がこのリポジトリの origin と違う

写すときは、前の版にあって今の版に無い本体のファイルを、写し先から消す（写し先自身の
tools/engine_files.txt が指していたファイルだけ）。commit、タグ、push はしない。
標準出力の最後に、変わったファイルを一行ずつ出す。呼び出した側が、それを読んでから commit する。

update は export の逆向きで、同じ決まりで写す。伏せる語の確かめはしない（公開された本体が元なので）。
写す前に、いまの版のタグ（v<版>）の中身と手元の本体を比べ、手元で直したファイルがあれば、一覧を出して
何も書かずに止まる（exit 3）。上書きしてよければ --overwrite を付ける。上書きした直しは git の履歴に残る。
タグが無くて比べられないときは、そう書いて取り込む。update の出力は、どの言語の学習者にも見せるので英語にする。

check は、伏せる語の検査を learner/release-deny.txt のある所（本体を公開する人のリポジトリ）でだけする。
本体を使うだけの人のリポジトリでは、名前が本体の語とたまたま重なっても落とさない。export では必ず検査する。
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST_FILE = Path("tools") / "engine_files.txt"
PRIVATE_PREFIXES = ("learner/", "CURRICULUM.md", "notes/", "lessons/", "prep/", "logs/", "docs/", "evals/")
# evals/ のうち、本体に入るのは使い方の文書だけ。材料と結果は学習者の記録。
PUBLIC_EXCEPTIONS = ("evals/README.md",)
TEXT_SUFFIXES = {".md", ".py", ".txt", ".json", ".yml", ".yaml", ".svg", ".toml", ".html", ".css", ".js", ""}
PUBLISHED = "https://github.com/shimo4228/unwritten-textbook.git"
ARROW = "->"


def read_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def engine_files(root: Path) -> list[Path]:
    """root の本体のファイル（root からの相対の道）。symlink は、指す先を追わずにそのまま一つと数える。"""
    found: set[Path] = set()
    for pattern in read_lines(root / LIST_FILE):
        if pattern.endswith("/**"):
            paths = (root / pattern[:-3]).rglob("*")
        else:
            paths = root.glob(pattern)
        for path in paths:
            if "__pycache__" in path.parts or ".git" in path.relative_to(root).parts[:1]:
                continue
            if path.is_symlink() or path.is_file():
                found.add(path.relative_to(root))
    return sorted(found)


def is_private(rel) -> bool:
    name = str(rel)
    return name.startswith(PRIVATE_PREFIXES) and name not in PUBLIC_EXCEPTIONS


def private_paths(files: list[Path]) -> list[str]:
    return [str(f) for f in files if is_private(f)]


def deny_words(root: Path) -> list[str]:
    words = []
    for line in read_lines(root / "learner" / "public-copy-names.txt"):
        if ARROW in line:
            words.append(line.split(ARROW, 1)[0].strip())
    words += read_lines(root / "learner" / "release-deny.txt")
    return [w for w in words if w]


def leaks(root: Path, files: list[Path], words: list[str]) -> list[str]:
    out = []
    for rel in files:
        for word in words:
            if word in str(rel):
                out.append(f"{rel}（ファイル名） {word}")
        path = root / rel
        if path.is_symlink() or path.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for word in words:
                if word in line:
                    out.append(f"{rel}:{number} {word}")
    return out


def version_problem(root: Path) -> str | None:
    version_file = root / "VERSION"
    if not version_file.exists():
        return "VERSION がありません"
    version = version_file.read_text(encoding="utf-8").strip()
    headings = [line for line in read_changelog(root) if line.startswith("## ")]
    if not any(line[3:].split()[:1] == [version] for line in headings):
        return f"CHANGELOG.md に「## {version}」の見出しがありません"
    return None


def read_changelog(root: Path) -> list[str]:
    path = root / "CHANGELOG.md"
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def origin(root: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), "remote", "get-url", "origin"],
        capture_output=True, text=True, check=False,
    )
    return result.stdout.strip()


def same_file(a: Path, b: Path) -> bool:
    if a.is_symlink() or b.is_symlink():
        return a.is_symlink() and b.is_symlink() and os.readlink(a) == os.readlink(b)
    return b.is_file() and a.read_bytes() == b.read_bytes()


def copy_engine(src: Path, dest: Path) -> list[str]:
    """src の本体を dest へ写し、dest にだけ残る前の版の本体のファイルを消す。変わった道を返す。"""
    new = engine_files(src)
    old = engine_files(dest)
    changed: list[str] = []
    for rel in old:
        if rel not in new and not is_private(rel):
            (dest / rel).unlink()
            changed.append(f"{rel}（削除）")
    for rel in new:
        source, target = src / rel, dest / rel
        if target.exists() or target.is_symlink():
            if same_file(source, target):
                continue
            target.unlink()
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_symlink():
            os.symlink(os.readlink(source), target)
        else:
            shutil.copy2(source, target)
        changed.append(str(rel))
    return changed


def edited_here(root: Path, published: Path) -> list[str] | None:
    """root の本体のうち、今の版のタグの中身から変わっているファイル。タグが無ければ None。"""
    version_file = root / "VERSION"
    if not version_file.exists():
        return None
    tag = f"v{version_file.read_text(encoding='utf-8').strip()}"
    git = ["git", "-C", str(published)]
    if subprocess.run([*git, "rev-parse", "-q", "--verify", f"refs/tags/{tag}"], capture_output=True, check=False).returncode:
        return None
    edited = []
    for rel in engine_files(root):
        shown = subprocess.run([*git, "show", f"{tag}:{rel.as_posix()}"], capture_output=True, check=False)
        path = root / rel
        here = os.readlink(path).encode() if path.is_symlink() else path.read_bytes()
        if shown.returncode == 0 and shown.stdout != here:
            edited.append(str(rel))
    return edited


def update(root: Path, published: Path, overwrite: bool) -> int:
    if not (published / LIST_FILE).exists():
        print(f"Not a checkout of the published engine ({LIST_FILE} is missing): {published}")
        return 2
    bad = private_paths(engine_files(published))
    if bad:
        print("Stopped. Nothing was written. The published list contains the learner's own files:")
        print("\n".join(bad))
        return 1
    edited = edited_here(root, published)
    if edited is None:
        print("The tag of your current version was not found, so files you changed yourself could not be checked. Read git diff afterwards")
    else:
        edited = [f for f in edited if not (published / f).exists() or not same_file(published / f, root / f)]
    if edited and not overwrite:
        print("Stopped. Nothing was written. These engine files were changed in this repository, and the new version would overwrite them:")
        print("\n".join(edited))
        print("Decide for each whether to keep your change. To take the new version, run again with --overwrite, then put back what you keep")
        return 3
    version_file = root / "VERSION"
    before = version_file.read_text(encoding="utf-8").strip() if version_file.exists() else "none"
    changed = copy_engine(published, root)
    print(f"Updated from {before} to {version_file.read_text(encoding='utf-8').strip()}")
    print("Changed files")
    print("\n".join(changed) if changed else "(none)")
    print("Your settings, notes and records were not touched. Read the sections for the versions in between in CHANGELOG.md")
    return 0


def fail(messages: list[str]) -> int:
    print("止めました。写し先には触れていません")
    print("\n".join(messages))
    return 1


def check(root: Path, need_version: bool, need_words: bool = False) -> list[str]:
    files = engine_files(root)
    problems = [f"一覧が学習者の設定か記録を含んでいます: {p}" for p in private_paths(files)]
    if not files:
        problems.append(f"{LIST_FILE} から本体のファイルが一つも見つかりません")
    publisher = need_words or (root / "learner" / "release-deny.txt").exists()
    found = leaks(root, files, deny_words(root)) if publisher else []
    if found:
        problems += ["伏せる語が本体に残っています"] + [f"  {line}" for line in found]
    if need_version:
        problem = version_problem(root)
        if problem:
            problems.append(problem)
    return problems


def report(changed: list[str]) -> None:
    print("変わったファイル")
    print("\n".join(changed) if changed else "（なし）")


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] not in ("list", "check", "export", "update"):
        print(__doc__)
        return 2
    command = argv[1]
    if command == "list":
        print("\n".join(str(f) for f in engine_files(ROOT)))
        return 0
    if command == "check":
        problems = check(ROOT, need_version=True)
        if problems:
            print("\n".join(problems))
            return 1
        print(f"本体のファイル {len(engine_files(ROOT))}、伏せる語の残り 0")
        return 0
    args = [a for a in argv[2:] if a != "--overwrite"]
    if command == "update" and not args:
        with tempfile.TemporaryDirectory() as tmp:
            published = Path(tmp) / "engine"
            if subprocess.run(["git", "clone", "-q", PUBLISHED, str(published)], check=False).returncode:
                print(f"Could not clone {PUBLISHED}")
                return 2
            return update(ROOT, published, "--overwrite" in argv)
    if len(args) != 1:
        print(__doc__)
        return 2
    other = Path(args[0]).resolve()
    if not (other / ".git").exists():
        print(f"git の作業ツリーではありません: {other}")
        return 2
    if other == ROOT or (origin(other) and origin(other) == origin(ROOT)):
        print("相手が、このリポジトリと同じです")
        return 2
    if command == "export":
        problems = check(ROOT, need_version=True, need_words=True)
        if problems:
            return fail(problems)
        changed = copy_engine(ROOT, other)
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        print(f"版 {version} を写しました。本体のファイル {len(engine_files(ROOT))}、伏せる語の残り 0")
        report(changed)
        return 0
    return update(ROOT, other, "--overwrite" in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
