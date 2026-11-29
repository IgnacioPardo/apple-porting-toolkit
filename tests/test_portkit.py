import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PortkitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.workspace = Path(tmp.name)
        self.repo = self.workspace / "toolkit"
        self.repo.mkdir()
        self.records = self.workspace / "records"
        shutil.copy(ROOT / "portkit.py", self.repo)
        shutil.copytree(ROOT / "knowledge", self.repo / "knowledge")
        shutil.copytree(ROOT / "templates", self.repo / "templates")

    def run_portkit(self, *args, records_dir=None):
        return subprocess.run(
            [sys.executable, str(self.repo / "portkit.py"), *args],
            cwd=self.workspace,
            env={
                **os.environ,
                "PORTKIT_RECORDS_DIR": str(records_dir or self.records),
            },
            capture_output=True,
            text=True,
        )

    def test_search_combines_platform_keyword_tag_and_evidence(self):
        result = self.run_portkit(
            "find", "guest speed", "--source", "ps2", "--tag", "no-jit",
            "--target", "tvos", "--evidence", "measured",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("knowledge/measure-ps2-guest-speed.md", result.stdout)
        self.assertNotIn("knowledge/trace-ps2-aot-startup.md", result.stdout)
        self.assertIn(
            "No matching lessons.",
            self.run_portkit("find", "--source", "psp", "--tag", "no-jit").stdout,
        )

    def test_start_prioritizes_topic_and_preserves_record_on_resume(self):
        args = (
            "start", "--source", "xbox360", "--target", "tvos",
            "--tag", "metal", "--limit", "1", "--record", "test-port",
        )
        result = self.run_portkit(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        path = self.records / "test-port.md"
        self.assertIn("knowledge/measure-renderer-before-rewrite.md", path.read_text())
        path.write_text("Previous findings\n")
        result = self.run_portkit(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Existing port record", result.stdout)
        self.assertEqual(path.read_text(), "Previous findings\n")

    def test_record_refuses_the_public_checkout(self):
        result = self.run_portkit(
            "start", "--source", "wii", "--target", "tvos",
            "--record", "local", records_dir=self.repo / "local",
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.repo / "local").exists())

    def test_draft_can_be_completed_without_disrupting_search(self):
        self.assertEqual(self.run_portkit("check").returncode, 0)
        args = (
            "new", "test-lesson", "--source", "any", "--target", "tvos",
            "--tag", "graphics", "--evidence", "proposed",
        )
        result = self.run_portkit(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        path = self.repo / "knowledge/test-lesson.md"
        draft = path.read_text()
        self.assertNotEqual(self.run_portkit(*args).returncode, 0)
        self.assertEqual(path.read_text(), draft)
        self.assertNotEqual(self.run_portkit("check").returncode, 0)
        self.assertIn("knowledge/measure-renderer-before-rewrite.md", self.run_portkit(
            "find", "--tag", "graphics",
        ).stdout)

        contents = "\n".join(
            "A synthetic observation." if line.startswith("<!-- PORTKIT:") else line
            for line in draft.splitlines()
        )
        path.write_text(contents + "\n")
        result = self.run_portkit("check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("knowledge/test-lesson.md", self.run_portkit(
            "find", "--evidence", "proposed",
        ).stdout)


if __name__ == "__main__":
    unittest.main()
