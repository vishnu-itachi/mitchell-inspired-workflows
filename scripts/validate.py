"""Check Software Factory skills and documentation. Requires PyYAML."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess

import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def validate_skill(folder):
    skill = folder / "SKILL.md"
    parts = skill.read_text().split("---\n", 2)
    require(len(parts) == 3 and not parts[0] and parts[2].strip(), f"{skill}: missing frontmatter or body")
    body = parts[2]
    prose = [line for line in body.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    require(prose, f"{skill}: heading without instructions")
    # Guard a reviewed sentence against accidental deletion. Live trials test behavior.
    if folder.name == "software-factory":
        rule = "Task acceptance alone does not authorize staging, committing, pushing or deploying."
        require(rule in " ".join(body.split()), f"{skill}: missing approval boundary")
    meta = yaml.safe_load(parts[1])
    name = folder.name
    require(isinstance(meta, dict) and meta.get("name") == name, f"{skill}: wrong name")
    require(len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name), f"Invalid name: {name}")
    desc = meta.get("description")
    require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024, f"{skill}: invalid description")

    path = folder / "agents/openai.yaml"
    data = yaml.safe_load(path.read_text())
    ui = data.get("interface") if isinstance(data, dict) else None
    require(isinstance(ui, dict), f"{path}: missing interface")
    for field in ("display_name", "short_description", "default_prompt"):
        require(isinstance(ui.get(field), str) and ui[field].strip(), f"{path}: invalid {field}")
    require(25 <= len(ui["short_description"]) <= 64, f"{path}: check short_description length")
    require(re.search(rf"\${re.escape(name)}(?![\w-])", ui["default_prompt"]), f"{path}: wrong skill reference")


def check_url(url):
    result = subprocess.run([
        "curl", "--silent", "--location", "--proto", "=https", "--max-time", "15",
        "--retry", "1", "--retry-max-time", "20", "--output", "/dev/null",
        "--write-out", "%{http_code}", url,
    ], capture_output=True, text=True)
    if result.returncode or not result.stdout.startswith("2"):
        print(f"{url} returned {result.stdout or 'no response'}")
    return result.stdout in {"404", "410"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true", help="also check HTTPS links with curl")
    args = parser.parse_args()
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    require(len(skills) == 13, "Expected 12 workflow skills and the Itachi Mode shortcut")
    readme = (ROOT / "README.md").read_text()
    for folder in skills:
        validate_skill(folder)
        require(f"(skills/{folder.name}/SKILL.md)" in readme, f"Missing README link for {folder.name}")

    catalog = (ROOT / "PROMPTS.md").read_text()
    sections = re.split(r"^## ", catalog, flags=re.M)[1:]
    counts = [len(re.findall(r"^### ", section, re.M)) for section in sections]
    require(counts == [6, 11, 7, 22, 3] and "49 prompt" in readme, f"Check catalog counts: {counts}")
    for entry in re.split(r"^### ", catalog, flags=re.M)[7:]:
        require(re.match(r"[^\n]+\n\n\*\*(Plan only|Read only|Verification|Implementation)\*\*\n\n~~~text\n.+?\n~~~",
                         entry, re.S) and entry.count("~~~") == 2, f"Check template: {entry.splitlines()[0]}")

    urls = set()
    docs = [ROOT / f for f in ("README.md", "PROMPTS.md", "workflows/README.md", "AGENTS.md")]
    docs.extend((ROOT / "evals").glob("*.md"))
    for doc in docs + list((ROOT / "skills").rglob("*.md")):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
            if link.startswith("https://"):
                urls.add(link)
                continue
            path, _, anchor = link.partition("#")
            target = (doc.parent / path).resolve() if path else doc
            require(target.is_relative_to(ROOT) and target.is_file(), f"{doc}: broken link {link}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
                ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(anchor in ids, f"{doc}: missing heading {link}")
    print(f"Validated {len(skills)} skills, 49 entries and local links.")
    if args.external:
        with ThreadPoolExecutor(max_workers=5) as pool:
            missing = sum(pool.map(check_url, sorted(urls)))
        require(not missing, f"{missing} external links returned 404 or 410")
        print(f"Checked {len(urls)} external URLs. Other non-success responses are advisory.")


if __name__ == "__main__":
    main()
