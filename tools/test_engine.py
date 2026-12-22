import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import engine


def write(root: Path, rel: str, text: str = "x\n") -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class EngineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.src = Path(self.tmp.name) / "src"
        self.dest = Path(self.tmp.name) / "dest"
        self.dest.mkdir()
        write(self.src, "tools/engine_files.txt", "# 一覧\nCLAUDE.md\nAGENTS.md\nVERSION\nCHANGELOG.md\ntools/*.py\n.claude/skills/**\n")
        write(self.src, "CLAUDE.md", "学習者が学ぶ\n")
        os.symlink("CLAUDE.md", self.src / "AGENTS.md")
        write(self.src, "VERSION", "0.1.0\n")
        write(self.src, "CHANGELOG.md", "# 変更の記録\n\n## 未公開\n\n## 0.1.0　2026-12-19\n\n- はじめの版\n")
        write(self.src, "tools/a.py")
        write(self.src, ".claude/skills/setup/SKILL.md")
        write(self.src, "learner/profile.md", "名前　太郎\n")
        write(self.src, "learner/public-copy-names.txt", "写し先: notes\n太郎さん -> 著者\n太郎 -> 著者\n")
        write(self.src, "notes/A-01.md", "太郎の記録\n")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_files_exclude_private_and_keep_symlink(self) -> None:
        files = [str(f) for f in engine.engine_files(self.src)]
        self.assertIn("AGENTS.md", files)
        self.assertIn(".claude/skills/setup/SKILL.md", files)
        self.assertFalse(any(f.startswith(("learner/", "notes/")) for f in files))

    def test_check_passes_when_clean(self) -> None:
        self.assertEqual(engine.check(self.src, need_version=True), [])

    def test_check_finds_name_in_engine(self) -> None:
        write(self.src, "learner/release-deny.txt", "# 語\n")
        write(self.src, "tools/a.py", "# 太郎が言った\n")
        problems = engine.check(self.src, need_version=True)
        self.assertTrue(any("tools/a.py:1 太郎" in p for p in problems))

    def test_check_finds_deny_word(self) -> None:
        write(self.src, "learner/release-deny.txt", "# 語\n秘密の仕事\n")
        write(self.src, "CLAUDE.md", "秘密の仕事の例\n")
        self.assertTrue(any("秘密の仕事" in p for p in engine.check(self.src, need_version=True)))

    def test_check_skips_names_where_engine_is_only_used(self) -> None:
        write(self.src, "tools/a.py", "# 太郎が言った\n")
        self.assertEqual(engine.check(self.src, need_version=True), [])
        self.assertTrue(engine.check(self.src, need_version=True, need_words=True))

    def test_check_reads_html(self) -> None:
        write(self.src, "tools/engine_files.txt", "VERSION\nCHANGELOG.md\ndemo/**\n")
        write(self.src, "demo/index.html", "<p>太郎</p>\n")
        self.assertTrue(engine.check(self.src, need_version=True, need_words=True))

    def published(self) -> Path:
        """0.1.0 のタグと、その先の 0.1.1 を持つ、公開された本体。"""
        write(self.src, "tools/engine_files.txt", "CLAUDE.md\nVERSION\nCHANGELOG.md\ntools/*.py\ntools/engine_files.txt\n")
        root = Path(self.tmp.name) / "published"
        root.mkdir()
        engine.copy_engine(self.src, root)
        git = ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.com"]
        quiet = {"check": True, "capture_output": True}
        subprocess.run([*git, "init", "-q"], **quiet)
        subprocess.run([*git, "add", "-A"], **quiet)
        subprocess.run([*git, "commit", "-qm", "v0.1.0"], **quiet)
        subprocess.run([*git, "-c", "tag.gpgsign=false", "tag", "v0.1.0"], **quiet)
        write(root, "VERSION", "0.1.1\n")
        write(root, "tools/a.py", "new\n")
        return root

    def run_update(self, published: Path, overwrite: bool = False) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = engine.update(self.src, published, overwrite)
        return code, out.getvalue()

    def test_update_takes_new_version(self) -> None:
        code, _ = self.run_update(self.published())
        self.assertEqual(code, 0)
        self.assertEqual((self.src / "tools/a.py").read_text(encoding="utf-8"), "new\n")
        self.assertEqual((self.src / "notes/A-01.md").read_text(encoding="utf-8"), "太郎の記録\n")

    def test_update_stops_before_overwriting_own_changes(self) -> None:
        published = self.published()
        write(self.src, "CLAUDE.md", "自分で直した決まり\n")
        code, out = self.run_update(published)
        self.assertEqual(code, 3)
        self.assertIn("CLAUDE.md", out)
        self.assertEqual((self.src / "VERSION").read_text(encoding="utf-8"), "0.1.0\n")
        self.assertEqual(self.run_update(published, overwrite=True)[0], 0)
        self.assertEqual((self.src / "CLAUDE.md").read_text(encoding="utf-8"), "学習者が学ぶ\n")

    def test_check_rejects_private_path_in_list(self) -> None:
        write(self.src, "tools/engine_files.txt", "CLAUDE.md\nVERSION\nCHANGELOG.md\nnotes/*.md\n")
        self.assertTrue(any("notes/A-01.md" in p for p in engine.check(self.src, need_version=True)))

    def test_check_needs_changelog_heading(self) -> None:
        write(self.src, "VERSION", "0.2.0\n")
        self.assertTrue(any("0.2.0" in p for p in engine.check(self.src, need_version=True)))

    def test_copy_writes_engine_only_and_removes_retired(self) -> None:
        write(self.dest, "tools/engine_files.txt", "tools/*.py\n")
        write(self.dest, "tools/old.py")
        write(self.dest, "learner/profile.md", "名前　花子\n")
        write(self.dest, "notes/B-01.md", "花子の記録\n")
        changed = engine.copy_engine(self.src, self.dest)
        self.assertIn("tools/old.py（削除）", changed)
        self.assertFalse((self.dest / "tools/old.py").exists())
        self.assertTrue((self.dest / "AGENTS.md").is_symlink())
        self.assertEqual((self.dest / "learner/profile.md").read_text(encoding="utf-8"), "名前　花子\n")
        self.assertTrue((self.dest / "notes/B-01.md").exists())
        self.assertFalse((self.dest / "notes/A-01.md").exists())
        self.assertEqual(engine.copy_engine(self.src, self.dest), [])


if __name__ == "__main__":
    unittest.main()
