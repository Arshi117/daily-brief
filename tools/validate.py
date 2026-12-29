#!/usr/bin/env python3
"""Validate this skill repo. Standard library only.

Usage:
    python3 -I tools/validate.py

Checks:
1. The maintainer files exist, and CLAUDE.md only imports AGENTS.md.
2. Each SKILL.md (repo root, or skills/<name>/) has a valid name and
   description, stays within SKILL_MAX_BYTES, and names every file in its
   references/ folder; every references/ path it names exists. A repo with no
   SKILL.md yet passes, and the output says so.
3. Relative Markdown links point at files that exist.
4. Python files in scripts/ and tools/ compile and document their usage.
5. VERSION matches the top entry of CHANGELOG.md.
6. Every folder under docs/ that holds files has a row in the AGENTS.md table
   "Where things go".
7. The project profile is at most 60 lines and has a `verified:` line.
8. No file git would commit holds an email address or a user-profile path, and
   nothing in local/ would be committed.

It proves form, not that the skill works: that takes a real run.
Exit code 0 when all checks pass, 1 otherwise.
"""

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["AGENTS.md", "CLAUDE.md", "README.md", "CHANGELOG.md", "VERSION", ".gitignore",
            "docs/agents/project-profile.md"]
SKILL_MAX_BYTES = 12000
DESCRIPTION_MAX = 1024
PROFILE, PROFILE_MAX_LINES = "docs/agents/project-profile.md", 60
TABLE_HEADING = "## Where things go"

FENCE = re.compile(r"^```.*?^```[^\n]*$", re.S | re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")
REFERENCE = re.compile(r"(?<![\w/.<-])references/[\w./-]+\.\w+")
EMAIL = re.compile(r"[\w.+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
EMAIL_OK = re.compile(r"^(?:noreply|git)@|@(?:[\w-]+\.)*example\.(?:com|org|net)$|@users\.noreply\.github\.com$")
USER_PATH = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9]|(?<![\w.])/(?:Users|home)/[A-Za-z0-9]")


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig")


def committed_files():
    """Files git tracks or would add, as repo-relative paths."""
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True)
    if out.returncode != 0:
        sys.exit("FAIL not a git repo, so the files to check cannot be listed; run git init first")
    names = {n for n in out.stdout.decode("utf-8").split("\0") if n}
    return sorted(n for n in names if (ROOT / n).is_file())


def frontmatter(text):
    """Return the top-level keys of the frontmatter, or None without one."""
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        return None
    fields, key = {}, None
    for line in match.group(1).splitlines():
        found = re.match(r"([\w-]+):\s*(.*)$", line)
        if found:
            key, value = found.groups()
            fields[key] = "" if re.fullmatch(r"[>|][+-]?", value) else value.strip()
        elif key and line.startswith(" "):
            fields[key] = f"{fields[key]} {line.strip()}".strip()
    return {k: v.strip("\"'") for k, v in fields.items()}


def check_required(files):
    failures = [f"missing file: {rel}" for rel in REQUIRED if not (ROOT / rel).is_file()]
    if (ROOT / "CLAUDE.md").is_file() and read("CLAUDE.md").strip() != "@AGENTS.md":
        failures.append("CLAUDE.md must contain only the line @AGENTS.md")
    return failures


def skill_entries(files):
    return [f for f in files if f == "SKILL.md" or re.fullmatch(r"skills/[^/]+/SKILL\.md", f)]


def check_skills(files):
    failures = []
    for entry in skill_entries(files):
        text = read(entry)
        folder = entry[:-len("SKILL.md")]
        size = len(text.encode("utf-8"))
        if size > SKILL_MAX_BYTES:
            failures.append(f"{entry}: {size} bytes, limit {SKILL_MAX_BYTES}: move detail to references/")
        fields = frontmatter(text)
        if fields is None:
            failures.append(f"{entry}: no frontmatter block")
        else:
            name, description = fields.get("name", ""), fields.get("description", "")
            if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
                failures.append(f"{entry}: name '{name}' must be 1-64 lowercase letters, digits or hyphens")
            elif folder and name != folder.split("/")[1]:
                failures.append(f"{entry}: name '{name}' differs from its folder")
            if not 0 < len(description) <= DESCRIPTION_MAX:
                failures.append(f"{entry}: description is {len(description)} characters, must be 1-{DESCRIPTION_MAX}")
        for rel in files:
            if rel.startswith(folder + "references/") and rel[len(folder):] not in text:
                failures.append(f"{rel}: not named in {entry}, so no agent will read it")
        for named in sorted(set(REFERENCE.findall(FENCE.sub("", text)))):
            if not (ROOT / folder / named).is_file():
                failures.append(f"{entry}: names {named}, which does not exist")
    return failures


def check_links(files):
    failures = []
    for rel in (f for f in files if f.endswith(".md")):
        for target in LINK.findall(FENCE.sub("", read(rel))):
            if re.match(r"[a-z][a-z0-9+.-]*:|#", target) or "<" in target:
                continue
            if not ((ROOT / rel).parent / target.split("#", 1)[0]).exists():
                failures.append(f"{rel}: broken link {target}")
    return failures


def check_scripts(files):
    failures = []
    for rel in files:
        if not rel.endswith(".py") or not {"scripts", "tools"} & set(rel.split("/")[:-1]):
            continue
        try:
            doc = ast.get_docstring(ast.parse(read(rel))) or ""
        except SyntaxError as error:
            failures.append(f"{rel}:{error.lineno}: does not compile: {error.msg}")
            continue
        if "usage" not in doc.lower():
            failures.append(f"{rel}: the docstring does not say how to run it (Usage:)")
    return failures


def check_version(files):
    if not {"VERSION", "CHANGELOG.md"} <= set(files):
        return []
    version = read("VERSION").strip()
    top = re.search(r"^## (\d+\.\d+\.\d+) - \d{4}-\d{2}-\d{2}\s*$", read("CHANGELOG.md"), re.M)
    if not top:
        return ["CHANGELOG.md: no entry like '## 1.2.3 - YYYY-MM-DD'"]
    if top.group(1) != version:
        return [f"VERSION is {version}, but the top CHANGELOG.md entry is {top.group(1)}"]
    return []


def check_docs_folders(files):
    if "AGENTS.md" not in files:
        return []
    table = read("AGENTS.md").partition(TABLE_HEADING)[2].partition("\n## ")[0]
    rows = "\n".join(line for line in table.splitlines() if line.startswith("|"))
    registered = set(re.findall(r"docs/([\w-]+)/", rows))
    used = {f.split("/")[1] for f in files if f.startswith("docs/") and f.count("/") > 1}
    return [f"docs/{name}/ is not in the AGENTS.md table '{TABLE_HEADING[3:]}'; registered: "
            f"{', '.join(sorted(registered))}. Move its files, or add a row for a new kind"
            for name in sorted(used - registered)]


def check_profile(files):
    if PROFILE not in files:
        return []
    lines = read(PROFILE).splitlines()
    failures = []
    if len(lines) > PROFILE_MAX_LINES:
        failures.append(f"{PROFILE}: {len(lines)} lines, limit {PROFILE_MAX_LINES}")
    if not any(line.startswith("verified:") for line in lines):
        failures.append(f"{PROFILE}: needs a 'verified:' line saying when it was last checked")
    return failures


def check_privacy(files):
    failures = [f"{f}: local/ is private and would be committed" for f in files if f.startswith("local/")]
    for rel in files:
        try:
            lines = read(rel).splitlines()
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(lines, 1):
            if any(not EMAIL_OK.search(found) for found in EMAIL.findall(line)):
                failures.append(f"{rel}:{number}: email address")
            if USER_PATH.search(line):
                failures.append(f"{rel}:{number}: user-profile path")
    return failures


CHECKS = [check_required, check_skills, check_links, check_scripts, check_version,
          check_docs_folders, check_profile, check_privacy]


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    files = committed_files()
    failures = [failure for check in CHECKS for failure in check(files)]
    for failure in failures:
        print(f"FAIL {failure}")
    if failures:
        print(f"{len(failures)} problem(s) in {len(files)} file(s)")
        sys.exit(1)
    note = "" if skill_entries(files) else "; no SKILL.md yet"
    print(f"ok: {len(CHECKS)} checks passed on {len(files)} file(s){note}")


if __name__ == "__main__":
    main()
