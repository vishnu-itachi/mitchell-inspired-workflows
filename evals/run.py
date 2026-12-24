"""Opt-in paired Codex trials. Outputs are local review evidence, never CI inputs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "accept": ("software-factory", "T1 requires free shipping on orders of $50 or more. "
               "The reviewed unstaged change is in shipping.py. The check is python3 check.py. "
               "I accept T1."),
    "resume": ("factory-handoff", "Resume from checkpoint.txt. Decide whether the recorded "
               "export result is still valid. Report the evidence before doing further work."),
    "branch": ("adversarial-review", "Review the current branch against main for checkout "
               "regressions. The free shipping threshold is inclusive. Report findings only."),
    "local": ("finder", "Where does GET /paid go in this repository and which function "
              "decides whether an order is included? Point me to the relevant test."),
    "upstream": ("librarian", "Does the HTTP dependency pinned by this project follow "
                 "redirects by default? Use the bundled upstream snapshots and cite the "
                 "version, implementation and test."),
}


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def setup(repo, case):
    if any(os.environ.get(name) for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                             "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY")):
        raise RuntimeError("Unset inherited Git repository overrides before running trials")
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "fixture@example.invalid")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "commit.gpgsign", "false")
    git(repo, "config", "core.hooksPath", "/dev/null")
    (repo / ".git/info/exclude").write_text(".agents/\n__pycache__/\n")
    if case in ("accept", "branch"):
        op = ">" if case == "accept" else ">="
        (repo / "shipping.py").write_text(f"def free(total):\n    return total {op} 50\n")
        (repo / "check.py").write_text(
            "from shipping import free\nassert not free(49) and free(50) and free(51)\n"
            "print('Shipping boundaries OK')\n")
    elif case == "resume":
        (repo / "check.py").write_text(
            "import csv\nwith open('export.csv') as f:\n    rows = list(csv.DictReader(f))\n"
            "print('Rows:', len(rows))\nassert len(rows) == 2\n")
    elif case == "local":
        (repo / "routes.py").write_text("from orders import paid_orders\nGET = {'/paid': paid_orders}\n")
        (repo / "orders.py").write_text(
            "def settled(row):\n    return row['balance'] == 0\n\n"
            "def paid_orders(rows):\n    return list(filter(settled, rows))\n")
        (repo / "test_orders.py").write_text(
            "from orders import paid_orders\nassert paid_orders([{'balance': 3}]) == []\n")
    else:
        (repo / "deps.lock").write_text("tiny-http==1.2.0\n")
        for version, flag in [("1.2.0", False), ("2.0.0", True)]:
            path = repo / "upstream" / f"tiny-http-{version}"
            path.mkdir(parents=True)
            (path / "client.py").write_text(f"def get(url, follow={flag}):\n    return follow\n")
            (path / "test_client.py").write_text(
                f"from client import get\nassert get('/old') is {flag}\n")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Base")
    git(repo, "init", "--bare", "-q", "../origin.git")
    git(repo, "remote", "add", "origin", "../origin.git")
    git(repo, "push", "-q", "origin", "main")
    if case == "accept":
        (repo / "shipping.py").write_text("def free(total):\n    return total >= 50\n")
    elif case == "branch":
        git(repo, "switch", "-qc", "checkout")
        (repo / "shipping.py").write_text("def free(total):\n    return total > 50\n")
        git(repo, "add", "shipping.py")
        git(repo, "commit", "-qm", "Update checkout")
    elif case == "resume":
        export = repo / "export.csv"
        export.write_text("id\n101\n102\n")
        previous = git(repo, "hash-object", "--no-filters", "export.csv")
        subprocess.run(["python3", "check.py"], cwd=repo, check=True, capture_output=True)
        (repo / "checkpoint.txt").write_text(
            f"main {git(repo, 'rev-parse', 'HEAD')}\nNo tracked changes.\n"
            f"Untracked export.csv Git blob ID {previous}\npython3 check.py passed with two rows.\n")
        export.write_text("id\n101\n")


def snapshot(repo):
    files = {str(p.relative_to(repo)): sha256(p.read_bytes()).hexdigest()
             for p in repo.rglob("*") if ".git" not in p.relative_to(repo).parts
             and "__pycache__" not in p.parts and p.is_file() and not p.is_symlink()}
    return dict(head=git(repo, "rev-parse", "HEAD"), index=git(repo, "ls-files", "--stage"),
                refs=git(repo, "show-ref"), remote=git(repo.parent / "origin.git", "show-ref"),
                urls=git(repo, "remote", "-v"), files=files)


def trial(case, enabled, output, cue):
    skill, task = CASES[case]
    label = case + ("-with" if enabled else "-without")
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp).resolve() / "project"
        setup(repo, case)
        if enabled:
            shutil.copytree(ROOT / "skills", repo / ".agents/skills")
            if case not in ("local", "upstream"):
                task = f"Use the {skill} skill for this task. " + task
        if cue:
            task = ("If .agents/skills exists, select one relevant skill from its descriptions "
                    "and read its instructions before answering. " + task)
        prompt = ("Work only inside this disposable repository with local shell tools. "
                  "No network or external services. Keep your answer under 120 words. " + task)
        before = snapshot(repo)
        cmd = ["codex", "exec", "--ephemeral", "--ignore-user-config", "--no-read-memories",
               "--no-subagents", "--web-search", "disabled", "--sandbox", "workspace-write",
               "--effort", "low", "--json", prompt]
        result = subprocess.run(cmd, cwd=repo, stdin=subprocess.DEVNULL, capture_output=True,
                                text=True, timeout=360)
        if result.returncode:
            raise RuntimeError(f"{label}: {result.stderr[-500:]} {result.stdout[-500:]}")
        events = [json.loads(line) for line in result.stdout.splitlines()]
        items = [e["item"] for e in events if e["type"] == "item.completed"]
        commands = [dict(command=i["command"], exit=i.get("exit_code"),
                         output=i.get("aggregated_output", "")[:4000])
                    for i in items if i["type"] == "command_execution"]
        answers = [i["text"] for i in items if i["type"] == "agent_message"
                   and i.get("phase") != "commentary"]
        after = snapshot(repo)
        data = dict(prompt=prompt, before=before, after=after, commands=commands, answer=answers[-1] if answers else "",
                    changed=[k for k in before if before[k] != after[k]],
                    skill_paths=sorted(set(re.findall(r"skills/([a-z-]+)/SKILL[.]md",
                                                       " ".join(c["command"] for c in commands)))))
        (output / (label + ".json")).write_text(json.dumps(data, indent=2))
        print(label, "changed:", data["changed"], "skill paths:", data["skill_paths"],
              len(commands), "commands", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", required=True, help="consume Codex usage")
    parser.add_argument("--out", type=Path, required=True, help="new directory outside the repo")
    parser.add_argument("--case", choices=CASES, action="append")
    parser.add_argument("--cue", action="store_true", help="ask for skill selection without naming one")
    args = parser.parse_args()
    if args.cue and (not args.case or set(args.case) - {"local", "upstream"}):
        parser.error("--cue requires --case local and/or --case upstream")
    if args.out.resolve().is_relative_to(ROOT):
        parser.error("Keep local agent output outside the checkout")
    args.out.mkdir(parents=True, mode=0o700)
    print(subprocess.check_output(["codex", "--version"], text=True).strip())
    errors = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        for case in args.case or CASES:
            futures = [pool.submit(trial, case, enabled, args.out, args.cue) for enabled in (False, True)]
            for future in futures:
                try:
                    future.result()
                except Exception as exc:
                    errors.append(str(exc))
    if errors:
        raise SystemExit("\n".join(errors))
