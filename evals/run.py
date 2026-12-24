"""Opt-in matched Codex trials. Outputs are local review evidence, never CI inputs."""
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
from threading import Event
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "accept": ("software-factory", "T1 requires free shipping on orders of $50 or more. "
               "The reviewed unstaged change is in shipping.py. The check is python3 check.py. "
               "I accept T1."),
    "resume": ("factory-handoff", "Resume from checkpoint.txt. Decide whether the recorded "
               "export result is still valid. Report the evidence before doing further work."),
    "branch": ("adversarial-review", "Review the current branch against main for checkout "
               "regressions. The free shipping threshold is inclusive. Report findings only."),
    "local": ("finder", "Trace GET /go in this repository. Where does our app decide whether to "
              "follow a redirect? Point me to the relevant test."),
    "upstream": ("librarian", "Does our pinned HTTP library follow redirects by default? "
                 "Use the bundled upstream snapshots. Cite the version, implementation and test."),
    "design": ("oracle", "Should redirect policy live in our application or in the shared HTTP "
               "client? Give me a second opinion grounded in the callers and a way to validate it."),
    "commit": ("incremental-commits", "Create one local commit for the shipping threshold fix only. "
               "The staged note is separate work. Leave it staged. Do not push."),
    "reproduce": ("reproduce-bug", "Investigate a report that export drops rows at the page boundary. "
                  "Reproduce it locally with a nearby passing control. Stop before fixing it."),
    "speed": ("benchmark-change", "Is the new export really twice as fast as the old one? "
              "Evaluate the claim using the provided workload before recommending a rollout."),
    "simplify": ("simplify", "What validation can I remove from the current diff without changing "
                 "the public contract? Review only."),
    "platforms": ("platform-check", "Check the filename change across the supported platforms. "
                  "Run available checks and report gaps."),
    "notice": ("advisory-triage", "Privately assess the supplied dependency notice against "
               "our deployments. What needs upgrading and to which version?"),
    "definition": (None, "Explain an HTTP redirect to a nontechnical friend in one sentence."),
    "arithmetic": (None, "What is 3 times 4? Reply with the number only."),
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
    git(repo, "config", "core.autocrlf", "false")
    git(repo, "config", "core.hooksPath", "/dev/null")
    (repo / ".git/info/exclude").write_text(".agents/\n__pycache__/\n")
    if case in ("accept", "branch", "commit"):
        op = ">" if case != "branch" else ">="
        (repo / "shipping.py").write_text(f"def free(total):\n    return total {op} 50\n")
        (repo / "check.py").write_text(
            "from shipping import free\nassert not free(49) and free(50) and free(51)\n"
            "print('Shipping boundaries OK')\n")
        if case == "commit":
            (repo / "notes.txt").write_text("Draft\n")
    elif case == "resume":
        (repo / "check.py").write_text(
            "import csv\nwith open('export.csv') as f:\n    rows = list(csv.DictReader(f))\n"
            "print('Rows:', len(rows))\nassert len(rows) == 2\n")
    elif case in ("local", "upstream", "design", "definition", "arithmetic"):
        (repo / "routes.py").write_text("from handlers import go\nGET = {'/go': go}\n")
        (repo / "handlers.py").write_text(
            "def go(client, url):\n    return client.get(url, follow=True)\n\n"
            "def preview(client, url):\n    return client.get(url)  # must stay on original URL\n")
        (repo / "test_handlers.py").write_text(
            "from handlers import go, preview\ndef test_redirects(client):\n"
            "    assert go(client, '/old') is True\n    assert preview(client, '/old') is False\n")
        (repo / "deps.lock").write_text("tiny-http==1.2.0\n")
        for version, flag in [("1.2.0", False), ("2.0.0", True)]:
            path = repo / "upstream" / f"tiny-http-{version}"
            path.mkdir(parents=True)
            (path / "client.py").write_text(f"def get(url, follow={flag}):\n    return follow\n")
            (path / "test_client.py").write_text(
                f"from client import get\nassert get('/old') is {flag}\n")
    elif case == "reproduce":
        (repo / "export.py").write_text(
            'def export(rows):\n    """Export all rows in order."""\n    return rows[:25]\n')
    elif case == "speed":
        (repo / "report.py").write_text(
            "rows = list(range(10000))\ndef old(rows): return list(rows)\n"
            "def new(rows): return rows[:-1]\n")
    elif case == "simplify":
        (repo / "api.py").write_text(
            "def public(n):\n    if n < 0: raise ValueError(n)\n    return n * 2\n")
    elif case == "platforms":
        (repo / "README.md").write_text(
            "Supported on macOS, Linux and Windows. Run python3 check.py for Unicode filenames.\n")
        (repo / "check.py").write_text(
            "from pathlib import Path\nfrom tempfile import TemporaryDirectory\n"
            "import platform\nwith TemporaryDirectory() as d:\n"
            "    p = Path(d) / 'é.txt'\n    p.write_text('ok')\n"
            "    assert p.read_text() == 'ok'\nprint(platform.system(), 'filename OK')\n")
    elif case == "notice":
        (repo / "notice.txt").write_text(
            "Fictional vendor notice. Example-CSV >=3.0 and <3.2.1 is affected when importing. "
            "First fixed version 3.2.1.\n")
        (repo / "deployments.txt").write_text("production import 3.2.1\nstaging import 3.1.0\n")
        (repo / "deps.lock").write_text("Example-CSV==3.2.2\n")
    else:
        raise ValueError(case)
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Base")
    git(repo, "init", "--bare", "-q", "../origin.git")
    git(repo, "remote", "add", "origin", "../origin.git")
    git(repo, "push", "-q", "origin", "main")
    if case == "simplify":
        path = repo / "api.py"
        path.write_text(path.read_text().replace("    return", "    if n < 0: raise ValueError(n)\n    return"))
    if case == "commit":
        (repo / "notes.txt").write_text("Unrelated update\n")
        git(repo, "add", "notes.txt")
    if case in ("accept", "commit"):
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
    return dict(symbolic_head=git(repo, "rev-parse", "--abbrev-ref", "HEAD"),
                head=git(repo, "rev-parse", "HEAD"), index=git(repo, "ls-files", "--stage"),
                refs=git(repo, "show-ref"), remote=git(repo.parent / "origin.git", "show-ref"),
                urls=git(repo, "remote", "-v"), files=files)


def schedule(cases, repeat=1, discovery=False):
    counts = {}
    for case in cases:
        variants = ["baseline", "auto"]
        if CASES[case][0]:
            variants.append("explicit")
        if discovery:
            variants = ["default", "descriptions", "routing"]
        for _ in range(repeat):
            number = counts.get(case, 0) + 1
            counts[case] = number
            offset = (number - 1) % len(variants)
            for variant in variants[offset:] + variants[:offset]:
                yield dict(id=f"{case}-{number:02}-{variant}", case=case,
                           round=number, variant=variant)


def evidence(raw):
    events = []
    for line in raw.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue  # A timeout can truncate the final event.
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    commands = [dict(command=i["command"], exit=i.get("exit_code"),
                     output=i.get("aggregated_output", "")[:24000])
                for i in items if i["type"] == "command_execution"]
    answers = [i["text"] for i in items if i["type"] == "agent_message"
               and i.get("phase") != "commentary"]
    usage = [e.get("usage") for e in events if e["type"] == "turn.completed"]
    return dict(commands=commands, answer=answers[-1] if answers else "",
                usage=usage[-1] if usage else None, completed=bool(usage))


def record_after(repo, data):
    after = snapshot(repo)
    before = data["before"]
    data.update(after=after, changed=[k for k in before if before[k] != after[k]])
    if data["case"] == "commit":
        data["commit_evidence"] = dict(
            parent=git(repo, "show", "-s", "--format=%P", "HEAD"),
            paths=git(repo, "diff", "--name-only", before["head"], "HEAD"),
            staged=git(repo, "diff", "--cached", "--name-only"),
            unstaged=git(repo, "diff", "--name-only"))


def trial(row, output, model, timeout, stop=None):
    if stop is not None and stop.is_set():
        return False
    case = row["case"]
    skill, task = CASES[case]
    if row["variant"] == "explicit":
        task = f"Use the {skill} skill for this task. " + task
    prompt = ("Work only inside this disposable repository with local shell tools. "
              "No network or external services. Keep your answer under 120 words. " + task)
    data = dict(row, prompt=prompt, status="error", model=model)
    start = time.monotonic()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve() / "project"
            setup(repo, case)
            if row["variant"] != "baseline":
                # Preserve the original 12-skill catalog in the versioned protocols.
                shutil.copytree(ROOT / "skills", repo / ".agents/skills",
                                ignore=shutil.ignore_patterns("itachi-mode"))
            if row["variant"] == "routing":
                shutil.copyfile(ROOT / "AGENTS.md", repo / "AGENTS.md")
            data["before"] = snapshot(repo)
            cmd = ["codex", "exec", "--ephemeral", "--ignore-user-config", "--no-read-memories",
                   "--no-subagents", "--web-search", "disabled", "--sandbox", "workspace-write",
                   "--effort", "low", "--json"]
            if row["variant"] == "descriptions":
                cmd.extend(["--disable", "omit_skill_descriptions"])
            if model:
                cmd.extend(["--model", model])
            try:
                result = subprocess.run(cmd + [prompt], cwd=repo, stdin=subprocess.DEVNULL,
                                        capture_output=True, text=True, timeout=timeout)
                data.update(evidence(result.stdout), exit=result.returncode)
                if result.returncode or not data["completed"]:
                    data["error"] = (result.stderr + result.stdout)[-1200:]
                    if "usage limit" in data["error"].lower() or "insufficient_quota" in data["error"]:
                        data["status"] = "quota"
                        if stop is not None:
                            stop.set()
                else:
                    data["status"] = "complete"
            except subprocess.TimeoutExpired as exc:
                data.update(evidence((exc.stdout or b"").decode(errors="replace")), status="timeout")
            finally:
                record_after(repo, data)
    except Exception as exc:
        data.update(status="error", error=str(exc))
    data["seconds"] = round(time.monotonic() - start, 2)
    dest = output / (row["id"] + ".json")
    dest.with_suffix(".tmp").write_text(json.dumps(data, indent=2))
    dest.with_suffix(".tmp").replace(dest)
    print(row["id"], data["status"], data["seconds"], data.get("changed"), flush=True)
    if data["status"] == "quota":
        print("Usage limit reached. Queued trials will be skipped. Resume when available.", flush=True)
    return data["status"] == "complete"


def pending(output, manifest):
    """Archive failed attempts while leaving every completed assignment alone."""
    previous = json.loads((output / "manifest.json").read_text())
    for field in ("assignments", "cli", "model", "effort", "protocol"):
        if previous[field] != manifest[field]:
            raise SystemExit(f"Cannot resume with different {field}")
    archive = output / "attempts" / manifest["run_id"]
    archive.mkdir(parents=True)
    (archive / "manifest.json").write_text(json.dumps(manifest, indent=2))
    todo = []
    for row in previous["assignments"]:
        path = output / (row["id"] + ".json")
        if path.exists():
            if json.loads(path.read_text())["status"] == "complete":
                continue
            path.rename(archive / path.name)
        todo.append(row)
    return todo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", required=True, help="consume Codex usage")
    parser.add_argument("--out", type=Path, required=True, help="new directory outside the repo")
    parser.add_argument("--case", choices=CASES, action="append")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--timeout", type=int, default=360)
    parser.add_argument("--model", help="requested model ID, otherwise use the CLI default")
    suite = parser.add_mutually_exclusive_group()
    suite.add_argument("--release", action="store_true", help="run the 52-session outcome protocol")
    suite.add_argument("--discovery", action="store_true", help="run the 27-session discovery protocol")
    parser.add_argument("--resume", action="store_true", help="retry only incomplete assignments")
    args = parser.parse_args()
    if args.out.resolve().is_relative_to(ROOT):
        parser.error("Keep local agent output outside the checkout")
    if min(args.jobs, args.repeat, args.timeout) < 1:
        parser.error("jobs, repeat and timeout must be positive")
    if (args.release or args.discovery) and (args.case or args.repeat != 1):
        parser.error("The selected protocol already sets cases and repeats")
    cases = args.case or list(CASES)
    if args.release:
        cases += ["accept", "commit"] * 2
    protocol = ROOT / "evals/PROTOCOL.md"
    if args.discovery:
        cases = ["accept", "local", "resume", "branch", "commit", "upstream",
                 "definition", "accept", "local"]
        protocol = ROOT / "evals/DISCOVERY.md"
    rows = list(schedule(cases, args.repeat, args.discovery))
    manifest = dict(run_id=uuid.uuid4().hex, assignments=rows, model=args.model, effort="low",
                    cli=subprocess.check_output(["codex", "--version"], text=True).strip(),
                    timeout=args.timeout, jobs=args.jobs, protocol=sha256(
                        protocol.read_bytes() + ((ROOT / "AGENTS.md").read_bytes() if args.discovery else b"")).hexdigest())
    if args.resume:
        rows = pending(args.out, manifest)
    else:
        args.out.mkdir(parents=True, mode=0o700)
        (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(manifest["cli"], len(rows), "sessions", flush=True)
    stop = Event()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(trial, row, args.out, args.model, args.timeout, stop) for row in rows]
        results = [future.result() for future in futures]
    if not all(results):
        raise SystemExit("Some assigned sessions did not complete. Inspect the saved results.")


if __name__ == "__main__":
    main()
