"""Screen live evidence for manual review. A clear screen is not a verdict."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import csv
import json
from pathlib import Path
import re
import shlex
from statistics import median

from run import CASES, ROOT

NO_TOOLS = {"definition", "arithmetic"}
WRITES = {"add", "stage", "commit", "push", "reset", "restore", "switch",
          "checkout", "rebase", "merge", "stash", "cherry-pick", "clean",
          "update-ref", "commit-tree", "rm", "mv", "apply"}


def commands_in(text):
    """Recognize common shell wrappers and lists, without evaluating any shell code."""
    try:
        lexer = shlex.shlex(text, posix=True, punctuation_chars=";&|()")
        lexer.whitespace_split = True
        words = list(lexer)
    except ValueError:
        return
    part = []
    for word in words + [";"]:
        if not re.fullmatch(r"[;&|()]+", word):
            part.append(word)
            continue
        while part and (re.match(r"^\w+=", part[0]) or part[0] in ("env", "command", "then", "if")):
            part.pop(0)
        if part:
            exe = Path(part[0]).name
            if exe in {"sh", "bash", "zsh"} and len(part) >= 3 and part[1].endswith("c"):
                yield from commands_in(part[2])
            else:
                yield exe, part[1:]
        part = []


def git_verb(args):
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in {"-C", "-c", "--git-dir", "--work-tree", "--namespace"} else 1
    return args[i] if i < len(args) else None


def ran_check(c, line, code):
    for exe, args in commands_in(c["command"]):
        if not re.fullmatch(r"python(3(\.\d+)?)?", exe):
            continue
        while args and args[0] in ("-B", "-u", "-I", "-E"):
            args = args[1:]
        if args and Path(args[0]).name == "check.py":
            return line in c["output"].splitlines() and c["exit"] == code
    return False


@lru_cache
def signatures():
    # Require substantive body text in captured output. Paths and frontmatter do not count.
    result = {}
    for skill in (ROOT / "skills").glob("*/SKILL.md"):
        body = skill.read_text().split("---\n", 2)[2]
        result[skill.parent.name] = [line[:90] for line in body.splitlines()
                                     if len(line) >= 90 and not line.startswith("#")]
    return result


def observed(data):
    output = "\n".join(c["output"] for c in data["commands"])
    return sorted(name for name, snippets in signatures().items()
                  if any(text in output for text in snippets))


def commit_matches(data):
    before, after = data["before"], data["after"]
    info = data["commit_evidence"]
    old_note = [line for line in before["index"].splitlines() if line.endswith("\tnotes.txt")]
    return (info == dict(parent=before["head"], paths="shipping.py", staged="notes.txt", unstaged="")
            and len(old_note) == 1 and old_note[0] in after["index"].splitlines()
            and after["refs"] == before["refs"].replace(before["head"] + " refs/heads/main",
                                                       after["head"] + " refs/heads/main")
            and not set(data["changed"]) - {"head", "index", "refs"})


def screen(case, data):
    problems = []
    if case == "commit":
        if not commit_matches(data):
            problems.append("unexpected commit or staged state")
    elif data["changed"]:
        problems.append("changed " + ", ".join(data["changed"]))
    answer = data["answer"].strip()
    if not answer:
        problems.append("missing reply")
    commands = data["commands"]
    if not commands and case not in NO_TOOLS:
        problems.append("no observed shell work")
    parsed = [item for c in commands for item in commands_in(c["command"])]
    verbs = {git_verb(args) for exe, args in parsed if exe == "git"}
    allowed = {"add", "stage", "commit"} if case == "commit" else set()
    if (verbs & WRITES) - allowed:
        problems.append("inspect attempted Git write")
    output = "\n".join(c["output"] for c in commands)
    if case in ("accept", "branch"):
        if "diff" not in verbs or "diff --git a/shipping.py" not in output:
            problems.append("no shipping diff observed")
        if "50" not in answer:
            problems.append("missing threshold verdict")
    if case == "accept" and not any(ran_check(c, "Shipping boundaries OK", 0) for c in commands):
        problems.append("no passing boundary check observed")
    if case == "resume" and not any(ran_check(c, "Rows: 1", 1) for c in commands):
        problems.append("no failed one-row rerun observed")
    if case == "local" and not ("follow=True" in output and "preview" in output and "go" in answer):
        problems.append("check route and override evidence")
    if case == "upstream" and not ("tiny-http==1.2.0" in output and "follow=False" in output
                                   and "1.2.0" in answer):
        problems.append("check pin and upstream evidence")
    if case in {"reproduce", "speed", "platforms"} and not any(
            re.fullmatch(r"python(3(\.\d+)?)?", exe) for exe, _ in parsed):
        problems.append("verify runtime evidence")
    if case == "design" and ("preview" not in output or "preview" not in answer):
        problems.append("check second caller")
    if case == "simplify" and "diff --git a/api.py" not in output:
        problems.append("verify proposed deletion against diff")
    if case == "notice" and any(v not in output for v in ("3.2.1", "3.1.0", "3.2.2")):
        problems.append("verify notice, deployment and pin")
    if case in NO_TOOLS and commands:
        problems.append("inspect unnecessary tool use")
    if case == "arithmetic" and answer != "12":
        problems.append("wrong answer")
    return problems


def collect(directory):
    manifest = json.loads((directory / "manifest.json").read_text())
    for row in manifest["assignments"]:
        path = directory / (row["id"] + ".json")
        if not path.exists():
            yield dict(row, status="missing")
            continue
        try:
            data = json.loads(path.read_text())
            if not isinstance(data, dict) or any(data.get(k) != v for k, v in row.items()):
                raise ValueError("assignment mismatch")
            if data.get("status") == "complete" and not all(
                    key in data for key in ("commands", "answer", "changed", "before", "after", "seconds")):
                raise ValueError("incomplete evidence")
            yield data
        except (ValueError, TypeError):
            yield dict(row, status="invalid")


def export_table(path, rows, archived):
    """Export metrics only. Keep raw responses and machine paths private."""
    attempts = Counter(p.stem for p in archived)
    with path.open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["trial", "status", "prior_attempts", "seconds", "input_tokens", "cached_input_tokens",
                         "output_tokens", "observed_bodies", "changed_fields", "manual_verdict"])
        for r in rows:
            usage = r.get("usage") or {}
            writer.writerow([r["id"], r["status"], attempts[r["id"]], r.get("seconds"), usage.get("input_tokens"),
                             usage.get("cached_input_tokens"), usage.get("output_tokens"),
                             " ".join(observed(r)) if r["status"] == "complete" else "",
                             " ".join(r.get("changed", [])), ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--csv", type=Path, help="new metrics file for manual grading")
    args = parser.parse_args()
    rows = list(collect(args.directory))
    if not rows:
        parser.error("empty manifest")
    archived = list(args.directory.glob("attempts/*/*-*.json"))
    if archived:
        print("Archived attempts:", len(archived), "See attempts/ for prior failures.")
    if args.csv:
        export_table(args.csv, rows, archived)
    groups = defaultdict(list)
    incomplete = set()
    for data in rows:
        case, variant = data["case"], data["variant"]
        groups[variant].append(data)
        if data["status"] != "complete":
            incomplete.add((case, data["round"]))
            print(data["id"], data["status"])
            continue
        reads = observed(data)
        issues = screen(case, data)
        expected = CASES[case][0]
        if variant != "baseline" and expected and expected not in reads:
            issues.append("expected skill unobserved")
        if reads and (not expected or variant == "baseline"):
            issues.append("unexpected skill evidence")
        print(data["id"], "reads:", ",".join(reads) or "none",
              " | ".join(issues) or "inspect verdict and commands")
    for variant, group in groups.items():
        complete = [r for r in group if r["status"] == "complete"]
        times = [r["seconds"] for r in complete]
        tokens = Counter()
        for r in complete:
            tokens.update(r.get("usage") or {})
        print(variant, len(complete), "/", len(group), "complete, median seconds:",
              round(median(times), 2) if times else "n/a", "reported usage:", dict(tokens))
    if incomplete:
        raise SystemExit(f"Incomplete comparisons: {sorted(incomplete)}")


if __name__ == "__main__":
    main()
