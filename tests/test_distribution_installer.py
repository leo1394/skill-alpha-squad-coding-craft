from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts/install_codex.py"
ROLE_NAMES = {"explorer", "worker", "tester", "researcher", "reviewer"}


class DistributionInstallerTest(unittest.TestCase):
    def run_installer(
        self,
        codex_home: Path,
        *arguments: str,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(INSTALLER),
                "--codex-home",
                str(codex_home),
                *arguments,
            ],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_install_repeat_and_explicit_updates(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            home = Path(temporary_directory) / "codex"
            first = self.run_installer(home)
            self.assertEqual(first.returncode, 0, first.stderr)
            skill = home / "skills/alpha-squad-coding-craft/SKILL.md"
            self.assertTrue(skill.is_file())
            role_dir = home / "agents"
            self.assertEqual({path.stem for path in role_dir.glob("*.toml")}, ROLE_NAMES)

            skill.write_text("local skill change\n", encoding="utf-8")
            explorer = role_dir / "explorer.toml"
            explorer.write_text("local agent change\n", encoding="utf-8")
            repeated = self.run_installer(home)
            self.assertEqual(repeated.returncode, 0, repeated.stderr)
            self.assertEqual(skill.read_text(encoding="utf-8"), "local skill change\n")
            self.assertEqual(explorer.read_text(encoding="utf-8"), "local agent change\n")

            updated = self.run_installer(home, "--force-skill")
            self.assertEqual(updated.returncode, 0, updated.stderr)
            self.assertIn("name: alpha-squad-coding-craft", skill.read_text(encoding="utf-8"))
            self.assertEqual(explorer.read_text(encoding="utf-8"), "local agent change\n")

            forced = self.run_installer(home, "--force-agents")
            self.assertEqual(forced.returncode, 0, forced.stderr)
            self.assertIn('name = "explorer"', explorer.read_text(encoding="utf-8"))

    def test_laya_marker_protects_skill_before_forced_role_updates(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            home = Path(temporary_directory) / "codex"
            target = home / "skills/alpha-squad-coding-craft"
            target.mkdir(parents=True)
            skill = target / "SKILL.md"
            skill.write_bytes(b"custom goal workflow")
            marker = target / ".oh-my-laya.manifest.json"
            marker.write_bytes(b'{"directories":[],"files":{}}')
            role = home / "agents/worker.toml"
            role.parent.mkdir()
            role.write_bytes(b"custom role")

            preview = self.run_installer(home, "--dry-run")
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertIn("Oh My Laya", preview.stdout)
            for options in (("--dry-run",), ("--force-agents",)):
                result = self.run_installer(home, "--force-skill", *options)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Oh My Laya", result.stderr)
                self.assertEqual(skill.read_bytes(), b"custom goal workflow")
                self.assertEqual(marker.read_bytes(), b'{"directories":[],"files":{}}')
                self.assertEqual(role.read_bytes(), b"custom role")
                self.assertFalse((target / "references").exists())
                self.assertFalse((role.parent / "explorer.toml").exists())

            marker.write_bytes(b"incomplete")
            result = self.run_installer(home, "--force-skill")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(marker.read_bytes(), b"incomplete")
            self.assertEqual(skill.read_bytes(), b"custom goal workflow")

    def test_dry_run_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            home = Path(temporary_directory) / "codex"
            result = self.run_installer(home, "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(home.exists())


if __name__ == "__main__":
    unittest.main()
