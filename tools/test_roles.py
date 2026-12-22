"""tools/roles.py の検査。python3 -m unittest tools/test_roles.py"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import roles as r  # noqa: E402


class RolesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.path = Path(tempfile.mkdtemp()) / "roles.md"
        self.path.write_text("# 頭\n\n説明の行\n\n- 場面　on a tablet at a desk\n- 言語\tan adult\n", encoding="utf-8")

    def test_load_reads_both_separators(self) -> None:
        self.assertEqual(r.load(self.path), {"場面": "on a tablet at a desk", "言語": "an adult"})

    def test_fill_replaces_every_slot(self) -> None:
        text = "read it <受ける人:場面>. The reader is <受ける人:言語>, <受ける人:場面>."
        self.assertEqual(r.fill(text, r.load(self.path)),
                         "read it on a tablet at a desk. The reader is an adult, on a tablet at a desk.")

    def test_fill_stops_on_missing_value(self) -> None:
        with self.assertRaises(SystemExit):
            r.fill("<受ける人:知識>", r.load(self.path))

    def test_text_without_slots_is_unchanged(self) -> None:
        self.assertEqual(r.fill("<置き場所> stays", {}), "<置き場所> stays")

    def test_example_fills_every_template(self) -> None:
        values = r.load(r.ROOT / "examples" / "roles.md")
        for p in r.TEMPLATES:
            self.assertEqual(r.missing(p.read_text(encoding="utf-8"), values), [], p)


if __name__ == "__main__":
    unittest.main()
