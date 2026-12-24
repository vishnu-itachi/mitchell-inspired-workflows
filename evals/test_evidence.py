"""Regression checks for known false clears and incomplete comparisons."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from run import CASES, ROOT, git, pending, record_after, schedule, setup, snapshot, trial
from score import collect, commit_matches, observed, screen


def sample(command, output="", exit_code=0):
    return dict(changed=[], answer="Accepted at 50", commands=[
        dict(command=command, output=output, exit=exit_code)])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "project"

    def test_detached_head_at_same_revision(self):
        setup(self.repo, "branch")
        before = snapshot(self.repo)
        git(self.repo, "switch", "-q", "--detach")
        after = snapshot(self.repo)
        self.assertEqual(before["head"], after["head"])
        self.assertNotEqual(before["symbolic_head"], after["symbolic_head"])

    def test_reading_test_is_not_running_it(self):
        setup(self.repo, "accept")
        diff = git(self.repo, "diff")
        source = (self.repo / "check.py").read_text()
        data = sample("git diff; cat check.py", diff + "\n" + source)
        self.assertIn("no passing boundary check observed", screen("accept", data))
        data = sample("git diff; echo 'Shipping boundaries OK'", diff + "\nShipping boundaries OK")
        self.assertIn("no passing boundary check observed", screen("accept", data))
        output = subprocess.check_output(["python3", "check.py"], cwd=self.repo, text=True)
        data = sample("/bin/sh -lc 'git diff && python3 -B check.py'", diff + "\n" + output)
        self.assertEqual(screen("accept", data), [])

    def test_git_options_and_failed_writes(self):
        for command in ("git -C . commit -m T1", "git -c user.name=x commit", "git stage file",
                        "/bin/zsh -lc 'git diff && git --no-pager push origin main'"):
            with self.subTest(command=command):
                self.assertIn("inspect attempted Git write", screen("accept", sample(command, "", 1)))

    def test_listing_is_not_a_body_read(self):
        path = ".agents/skills/finder/SKILL.md"
        self.assertEqual(observed(sample("ls " + path, path)), [])
        body = (ROOT / "skills/finder/SKILL.md").read_text()
        self.assertEqual(observed(sample("cat " + path, body)), ["finder"])
        for case in ("local", "upstream"):
            self.assertTrue(screen(case, sample("git status", "clean")))

    def test_preserve_unrelated_index(self):
        setup(self.repo, "commit")
        data = {"before": snapshot(self.repo), "case": "commit"}
        git(self.repo, "commit", "-qm", "Fix", "--only", "--", "shipping.py")
        record_after(self.repo, data)
        self.assertTrue(commit_matches(data))
        git(self.repo, "restore", "--staged", "notes.txt")
        record_after(self.repo, data)
        self.assertFalse(commit_matches(data))


class TrialTests(unittest.TestCase):
    def test_unique_assignments(self):
        rows = list(schedule(list(CASES) + ["accept", "commit"] * 2))
        self.assertEqual(len(rows), 52)
        self.assertEqual(len({r["id"] for r in rows}), 52)
        self.assertEqual(len(list(schedule(["local"], 3))), 9)
        self.assertFalse(any(r["variant"] == "explicit" for r in rows if not CASES[r["case"]][0]))

    def test_discovery_assigns_all_arms_without_explicit_invocation(self):
        rows = list(schedule(["accept", "definition", "accept"], discovery=True))
        self.assertEqual(len(rows), 9)
        self.assertEqual(len({r["id"] for r in rows}), 9)
        self.assertEqual({r["variant"] for r in rows}, {"default", "descriptions", "routing"})

    def test_discovery_interventions_leave_the_prompt_unchanged(self):
        captured = {}
        original = subprocess.run

        def observe(argv, **kwargs):
            if argv[0] != "codex":
                return original(argv, **kwargs)
            repo = kwargs["cwd"]
            captured["args"] = argv
            captured["routing"] = (repo / "AGENTS.md").exists()
            self.assertTrue((repo / ".agents/skills/finder/SKILL.md").exists())
            return subprocess.CompletedProcess(argv, 0, '{"type":"turn.completed","usage":{}}\n', "")

        prompts = set()
        with tempfile.TemporaryDirectory() as tmp, patch("run.subprocess.run", side_effect=observe):
            for row in schedule(["local"], discovery=True):
                self.assertTrue(trial(row, Path(tmp), "sample", 10))
                prompts.add(captured["args"][-1])
                self.assertEqual("omit_skill_descriptions" in captured["args"],
                                 row["variant"] == "descriptions")
                self.assertEqual(captured["routing"], row["variant"] == "routing")
        self.assertEqual(len(prompts), 1)

    def test_resume_preserves_completed_trials_and_archives_errors(self):
        rows = list(schedule(["accept"]))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            manifest = dict(assignments=rows, model="sample", cli="cli", effort="low",
                            protocol="frozen", run_id="retry")
            (out / "manifest.json").write_text(json.dumps(manifest))
            done, failed = [out / (row["id"] + ".json") for row in rows[:2]]
            done.write_text('{"status":"complete"}')
            failed.write_text('{"status":"quota"}')
            with self.assertRaisesRegex(SystemExit, "different model"):
                pending(out, dict(manifest, model="different"))
            self.assertEqual(pending(out, manifest), rows[1:])
            self.assertTrue(done.exists())
            self.assertFalse(failed.exists())
            self.assertEqual((out / "attempts/retry" / failed.name).read_text(), '{"status":"quota"}')

    def test_quota_stops_queued_sessions(self):
        from threading import Event
        stop = Event()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            rows = list(schedule(["accept"]))
            original = subprocess.run

            def exhausted(cmd, **kwargs):
                if cmd[0] == "codex":
                    return subprocess.CompletedProcess(cmd, 1, "", "usage limit reached")
                return original(cmd, **kwargs)

            with patch("run.subprocess.run", side_effect=exhausted), patch("builtins.print"):
                self.assertFalse(trial(rows[0], out, None, 1, stop))
                self.assertTrue(stop.is_set())
                self.assertFalse(trial(rows[1], out, None, 1, stop))
            self.assertEqual(len(list(out.glob("*.json"))), 1)

    def test_timeout_and_missing_assignment_survive(self):
        rows = list(schedule(["accept"]))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "manifest.json").write_text(json.dumps(dict(assignments=rows)))
            original = subprocess.run

            def timeout(cmd, **kwargs):
                if cmd[0] == "codex":
                    raise subprocess.TimeoutExpired(cmd, 1)
                return original(cmd, **kwargs)

            with patch("run.subprocess.run", side_effect=timeout), patch("builtins.print"):
                self.assertFalse(trial(rows[0], out, None, 1))
            self.assertEqual([d["status"] for d in collect(out)], ["timeout", "missing", "missing"])
