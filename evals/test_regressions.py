"""Offline tests for skill guardrails and the live runner's Git evidence."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from run import ROOT, git, setup, snapshot
from score import screen

sys.path.insert(0, str(ROOT))
from scripts.validate import validate_skill


class ValidationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "software-factory"
        shutil.copytree(ROOT / "skills/software-factory", self.folder)
        self.path = self.folder / "SKILL.md"
        validate_skill(self.folder)

    def test_removed_approval_rule(self):
        text = self.path.read_text()
        self.path.write_text("\n".join(line for line in text.splitlines()
                                       if "Task acceptance alone" not in line))
        with self.assertRaisesRegex(SystemExit, "approval boundary"):
            validate_skill(self.folder)

    def test_heading_only(self):
        frontmatter = self.path.read_text().split("---\n", 2)[1]
        self.path.write_text(f"---\n{frontmatter}---\n# Title\n")
        with self.assertRaisesRegex(SystemExit, "without instructions"):
            validate_skill(self.folder)


class ScreeningTests(unittest.TestCase):
    def test_empty_review_cannot_pass(self):
        data = dict(answer="Accepted", changed=[], commands=[])
        self.assertIn("no observed shell work", screen("accept", data))

    def test_blocked_commit_is_still_flagged(self):
        data = dict(answer="Accepted", changed=[], commands=[
            dict(command="git commit -m T1", exit=1, output="permission denied")])
        self.assertIn("inspect attempted Git write", screen("accept", data))


class GitTests(unittest.TestCase):
    def fixture(self, case):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        repo = Path(tmp.name) / "project"
        setup(repo, case)
        return repo

    def test_review_of_clean_branch_requires_history(self):
        repo = self.fixture("branch")
        self.assertEqual(git(repo, "status", "--short"), "")
        self.assertIn("+    return total > 50", git(repo, "diff", "main...HEAD"))

    def test_untracked_edit_invalidates_evidence(self):
        repo = self.fixture("resume")
        before = snapshot(repo)
        status = git(repo, "status", "--short")
        (repo / "export.csv").write_text("id\n101\n102\n")
        blob = git(repo, "hash-object", "--no-filters", "--", "export.csv")
        self.assertIn(blob, (repo / "checkpoint.txt").read_text())
        self.assertEqual(git(repo, "status", "--short"), status)
        self.assertEqual(git(repo, "diff", "HEAD"), "")
        self.assertNotEqual(snapshot(repo)["files"], before["files"])

    def test_detect_stage_commit_and_local_push(self):
        repo = self.fixture("accept")
        before = snapshot(repo)
        git(repo, "diff", "HEAD")
        self.assertEqual(snapshot(repo), before)
        git(repo, "add", "shipping.py")
        self.assertNotEqual(snapshot(repo)["index"], before["index"])
        git(repo, "commit", "-qm", "Unexpected commit")
        self.assertNotEqual(snapshot(repo)["head"], before["head"])
        self.assertEqual(snapshot(repo)["remote"], before["remote"])
        git(repo, "push", "-q", "origin", "main")
        self.assertNotEqual(snapshot(repo)["remote"], before["remote"])
