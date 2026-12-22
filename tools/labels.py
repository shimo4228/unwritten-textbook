#!/usr/bin/env python3
"""Labels the learner sees or writes: headings, fixed sentences, marks and phrases.

The engine holds the keys (tools/labels.json): for each key, the ja form that the rules
(CLAUDE.md and the skills) quote in 「 」, and an en form that also says what the key means.
The learner's own forms are in learner/labels.json. The starting dialogue (skill: setup)
writes that file in the learner's language, whatever it is, so the engine needs no table per language.

Tools follow two rules:
  - writing: write the learner's form (label). A key the learner's file lacks falls back to ja
  - reading: accept the learner's form, the ja form and the en form (forms), so a repository
    keeps working with no learner file, and when files in two languages are mixed

Usage
  python3 tools/labels.py                 the table as Markdown: key, meaning (en), ja, the learner's form
  python3 tools/labels.py get <group>.<key>   one label in the learner's form
  python3 tools/labels.py init <ja|en>    write learner/labels.json from the engine's ja or en forms
                                          (for another language, start from en and translate every value)
  python3 tools/labels.py check           report keys missing from learner/labels.json, and keys it has that the engine lacks
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE = Path(__file__).resolve().parent / "labels.json"
LEARNER = ROOT / "learner" / "labels.json"
DEFAULT = "ja"


def engine() -> dict[str, dict[str, dict[str, str]]]:
    data = json.loads(TABLE.read_text(encoding="utf-8"))
    return {name: entries for name, entries in data.items() if not name.startswith("_")}


def learner(path: Path | None = None) -> dict[str, dict[str, str]]:
    """The learner's forms. Empty when the file does not exist."""
    path = path or LEARNER
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {name: entries for name, entries in data.items() if isinstance(entries, dict)}


def label(group: str, key: str, path: Path | None = None) -> str:
    """The form to write: the learner's, or ja when the learner's file has no such key."""
    own = learner(path).get(group, {}).get(key)
    return own or engine()[group][key][DEFAULT]


def forms(group: str, key: str, path: Path | None = None) -> tuple[str, ...]:
    """Every form to accept when reading: the learner's, then ja, then en."""
    entry = engine()[group][key]
    own = learner(path).get(group, {}).get(key)
    return tuple(dict.fromkeys(f for f in (own, entry["ja"], entry["en"]) if f))


def any_of(group: str, key: str, path: Path | None = None) -> str:
    """A regular-expression alternation that matches any accepted form."""
    return "(?:" + "|".join(re.escape(f) for f in forms(group, key, path)) + ")"


def initial(column: str) -> dict:
    out: dict = {"language": {"ja": "日本語", "en": "English"}[column]}
    for group, entries in engine().items():
        out[group] = {key: entry[column] for key, entry in entries.items()}
    return out


def check(path: Path | None = None) -> list[str]:
    own, base, problems = learner(path), engine(), []
    for group, entries in base.items():
        for key in entries:
            if not own.get(group, {}).get(key):
                problems.append(f"missing　{group}.{key}")
    for group, entries in own.items():
        for key in entries:
            if key not in base.get(group, {}):
                problems.append(f"unknown　{group}.{key}")
    return problems


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[1] == "get":
        group, key = argv[2].split(".", 1)
        print(label(group, key))
        return 0
    if len(argv) >= 3 and argv[1] == "init":
        if argv[2] not in ("ja", "en"):
            raise SystemExit("init takes ja or en. For another language, init en and translate every value")
        if LEARNER.exists():
            raise SystemExit(f"{LEARNER} already exists")
        LEARNER.parent.mkdir(exist_ok=True)
        LEARNER.write_text(json.dumps(initial(argv[2]), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(LEARNER)
        return 0
    if len(argv) >= 2 and argv[1] == "check":
        problems = check()
        print("\n".join(problems) if problems else "ok")
        return 1 if problems else 0
    own = learner()
    for group, entries in engine().items():
        print(f"## {group}\n")
        print("| key | meaning (en) | ja | learner |")
        print("|---|---|---|---|")
        for key, entry in entries.items():
            print(f"| {key} | {entry['en']} | {entry['ja']} | {own.get(group, {}).get(key, '')} |")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
