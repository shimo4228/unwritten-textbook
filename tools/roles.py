#!/usr/bin/env python3
"""Fill the learner-specific slots in the checking roles' templates.

The checking roles (skill: night-run cold-read.md, read-through.md, solve-draft.md, solve.md,
and skill: weakness-mode ladder.md) read in place of the person who takes the lessons. Who that
person is (where they read, their language, what they know) differs per learner, so the templates
hold slots of the form <受ける人:key>, and the values are in learner/roles.md, one per line:

  - <key>　<value>

(The separator is a full-width space or a tab.) A new learner copies examples/roles.md and
rewrites the values at setup.

Usage
  python3 tools/roles.py <template>      print the template with every slot filled
  python3 tools/roles.py check           report templates whose slots have no value in learner/roles.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALUES = ROOT / "learner" / "roles.md"
TEMPLATES = [
    ROOT / ".claude/skills/night-run/cold-read.md",
    ROOT / ".claude/skills/night-run/read-through.md",
    ROOT / ".claude/skills/night-run/solve-draft.md",
    ROOT / ".claude/skills/night-run/solve.md",
    ROOT / ".claude/skills/weakness-mode/ladder.md",
]
SLOT = re.compile(r"<受ける人:([^>]+)>")
LINE = re.compile(r"^- (\S+)[　\t]+(.+?)\s*$")


def load(path: Path = VALUES) -> dict[str, str]:
    if not path.exists():
        return {}
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = LINE.match(line)
        if m:
            values[m.group(1)] = m.group(2)
    return values


def missing(text: str, values: dict[str, str]) -> list[str]:
    return sorted({k for k in SLOT.findall(text) if k not in values})


def fill(text: str, values: dict[str, str] | None = None) -> str:
    """Replace every <受ける人:key>. Stops with an error if a key has no value."""
    values = load() if values is None else values
    lack = missing(text, values)
    if lack:
        sys.exit(f"{VALUES} に値が無い: {', '.join(lack)}")
    return SLOT.sub(lambda m: values[m.group(1)], text)


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    if argv[0] == "check":
        values = load()
        bad = [f"{p.relative_to(ROOT)}: {', '.join(missing(p.read_text(encoding='utf-8'), values))}"
               for p in TEMPLATES if missing(p.read_text(encoding="utf-8"), values)]
        print("\n".join(bad) if bad else "ok")
        return 1 if bad else 0
    sys.stdout.write(fill(Path(argv[0]).read_text(encoding="utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
