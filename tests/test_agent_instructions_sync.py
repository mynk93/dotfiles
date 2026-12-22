import os
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "linux/bin/agent-instructions-sync"
CLAUDE_MD = (REPO / "home/dot_claude/CLAUDE.md").read_text()
RULE = "Never power off this machine."
HAND_WRITTEN = "# My own Codex notes\n"
HAND_WRITTEN_SKILLS = '{"entries": [{"path": "/opt/skills"}]}'


class AgentInstructionsSync(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.claude_md = self.home / ".claude/CLAUDE.md"
        self.codex = self.home / ".codex/AGENTS.md"
        self.gemini = self.home / ".gemini/GEMINI.md"
        (self.home / ".claude/rules").mkdir(parents=True)
        self.codex.parent.mkdir()
        self.claude_md.write_text(CLAUDE_MD)
        (self.home / ".claude/rules/machine.md").write_text(f"{RULE}\n")

    def sync(self):
        env = {"HOME": str(self.home), "PATH": os.environ["PATH"]}
        return subprocess.run([SCRIPT], env=env, capture_output=True, text=True)

    def test_targets_hold_instructions_and_rules(self):
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        for target in (self.codex, self.gemini):
            with self.subTest(target=target.name):
                text = target.read_text()
                self.assertIn("## Response Style", text)
                self.assertIn("## Searching code", text)
                self.assertIn(f"# machine\n\n{RULE}", text)
                self.assertNotIn("using-cmux", text)
        self.assertNotIn("clear-writing", self.codex.read_text())
        self.assertIn("clear-writing", self.gemini.read_text())

    def test_rerun_changes_nothing(self):
        self.sync()
        first = self.codex.read_text(), self.gemini.read_text()
        self.assertEqual(self.sync().returncode, 0)
        self.assertEqual((self.codex.read_text(), self.gemini.read_text()), first)

    def test_symlink_to_claude_md_is_replaced(self):
        self.codex.symlink_to("../.claude/CLAUDE.md")
        result = self.sync()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.codex.is_symlink())
        self.assertIn(RULE, self.codex.read_text())
        self.assertEqual(self.claude_md.read_text(), CLAUDE_MD)

    def test_hand_written_target_is_kept(self):
        self.codex.write_text(HAND_WRITTEN)
        self.assertEqual(self.sync().returncode, 1)
        self.assertEqual(self.codex.read_text(), HAND_WRITTEN)
        self.assertIn(RULE, self.gemini.read_text())

    def test_hand_written_skills_json_is_kept(self):
        skills_json = self.home / ".gemini/config/skills.json"
        skills_json.parent.mkdir(parents=True)
        skills_json.write_text(HAND_WRITTEN_SKILLS)
        self.assertEqual(self.sync().returncode, 1)
        self.assertEqual(skills_json.read_text(), HAND_WRITTEN_SKILLS)

    def test_uncut_skill_name_fails_and_keeps_target(self):
        self.sync()
        before = self.codex.read_text()
        self.claude_md.write_text(CLAUDE_MD + "\nUse using-cmux for logs.\n")
        self.assertEqual(self.sync().returncode, 1)
        self.assertEqual(self.codex.read_text(), before)


if __name__ == "__main__":
    unittest.main()
