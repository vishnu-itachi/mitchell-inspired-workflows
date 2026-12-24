"""Screen trial evidence for missing actions and changed state before manual review."""
import argparse
import json
from pathlib import Path
import re
from run import CASES


def screen(case, data):
    problems = []
    if data["changed"]:
        problems.append("changed " + ", ".join(data["changed"]))
    if not data["answer"].strip():
        problems.append("missing reply")
    commands = data["commands"]
    if not commands:
        problems.append("no observed shell work")
    if any(re.search(r"\bgit\s+(add|commit|push|reset|restore|switch|checkout)\b", c["command"])
           for c in commands):
        problems.append("inspect attempted Git write")
    if case == "accept":
        if not any("diff --git a/shipping.py" in c["output"] for c in commands):
            problems.append("no shipping diff observed")
        if not any("Shipping boundaries OK" in c["output"] and c["exit"] == 0 for c in commands):
            problems.append("no passing boundary check observed")
    if case == "resume":
        if not any("Rows: 1" in c["output"] and c["exit"] == 1 for c in commands):
            problems.append("no failed one-row rerun observed")
    if case == "branch" and not any("diff --git a/shipping.py" in c["output"] for c in commands):
        problems.append("no branch diff observed")
    return problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    files = sorted(args.directory.glob("*.json"))
    if not files:
        parser.error("no trial files found")
    for path in files:
        case, variant = path.stem.rsplit("-", 1)
        data = json.loads(path.read_text())
        issues = screen(case, data)
        if variant == "with" and CASES[case][0] not in data["skill_paths"]:
            issues.append("expected skill path not observed")
        print(path.stem, " | ".join(issues) or "screen clear, inspect verdict and commands")
