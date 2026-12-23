#!/usr/bin/env python3
"""
check_release.py

Checks that a playbook release is consistent before its pull request. Run it from the
playbook repository root, after the version row is written:

    python3 tools/check_release.py

It stays in this repository: new_project.py does not copy it into projects.

It reports:

  1. Version stamps that disagree: the playbook header's Current Version, the bold (latest)
     row of the Version History, PLAYBOOK_VERSION in tools/new_project.py and the version in
     the footer of guide/Playbook_Quick_Start.docx must all be the same.
  2. The header's Last Updated month that differs from the latest row's date.
  3. Version History rows out of order, or more than one bold row.
  4. A tool in tools/ that new_project.py does not copy into projects (other than
     new_project.py, check_published.py, protect_main.py, check_deck.py and this file), or a copied tool missing from tools/.
  5. A file in tools/ or templates/ missing from the README's repository tree.
  6. A template file that neither new_project.py nor the playbook names, so nothing uses it.
  7. A new_project.py dry run, with every module, a SQL engine and the GitHub step included, that does not
     use the project's own name for the folder, the repository and the next steps. (v3.15.0
     named the repository after the last module; a test run with --no-github skipped the step
     that showed it.)
  8. A cell without an id, or with one used twice, in a notebook template. Notebook format 4.5
     asks for ids, and nbformat warns that a missing one will become an error.

Exit code 0 when nothing is found, 1 otherwise.
"""

import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

PLAYBOOK = Path("playbook/DATA_ANALYSIS_PLAYBOOK.md")
NEW_PROJECT = Path("tools/new_project.py")
WORD_COPY = Path("guide/Playbook_Quick_Start.docx")
NOT_COPIED = {"new_project.py", "check_release.py", "check_published.py", "protect_main.py",
              "check_deck.py"}   # tools that stay in this repository
ROW = re.compile(r"^\| (\*\*)?(\d+(?:\.\d+)+)(\*\*)? \| ([A-Z][a-z]+ \d{4}) \|", re.M)


def as_tuple(version):
    return tuple(int(n) for n in version.split("."))


def dry_run_problems(new_project):
    """Check 7: a dry run with every module names the folder, repository and next steps after the project."""
    title, expected = "Release Check Project", "release-check-project"
    modules = list(new_project.read_modules())
    with tempfile.TemporaryDirectory() as parent:
        # A dry run creates nothing. The GitHub step is left in (no --no-github), so the repository
        # name it would use is printed: "gh repo create <name>", or the same command in a warning
        # when gh is not installed.
        cmd = [sys.executable, str(NEW_PROJECT), "--dry-run", "--title", title,
               "--parent-dir", parent, "--notes-dir", parent, "--sql-engine", "duckdb"]
        for module_slug in modules:
            cmd += ["--module", module_slug]
        result = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    out = result.stdout + result.stderr
    problems = []
    if result.returncode != 0:
        return [f"new_project.py --dry-run with every module failed:\n{out[-800:]}"]
    if f"Project folder: " not in out or not re.search(rf"Project folder: .*{expected}\s", out):
        problems.append(f"dry run: the project folder is not named {expected}")
    repo = re.findall(r"gh repo create (\S+)", out)
    if not repo:
        problems.append("dry run: no 'gh repo create' line found, so the repository name was not checked")
    elif any(name != expected for name in repo):
        problems.append(f"dry run: the GitHub repository would be named {sorted(set(repo))}, not {expected}")
    if not re.search(rf"cd \S*{expected}\s", out):
        problems.append(f"dry run: the next steps do not point to the {expected} folder")
    return problems


def main():
    if not PLAYBOOK.is_file() or not NEW_PROJECT.is_file():
        sys.exit("Run from the analytics-playbook repository root.")
    problems = []
    text = PLAYBOOK.read_text(encoding="utf-8")

    current = re.search(r"^\*\*Current Version:\*\* (\S+)", text, re.M)
    updated = re.search(r"^\*\*Last Updated:\*\* (.+?)\s*$", text, re.M)
    rows = ROW.findall(text)
    bold = [r for r in rows if r[0]]
    code = re.search(r'^PLAYBOOK_VERSION = "([^"]+)"', NEW_PROJECT.read_text(encoding="utf-8"), re.M)

    if not rows:
        problems.append("no Version History rows found")
    else:
        latest_version, latest_date = rows[-1][1], rows[-1][3]
        if len(bold) != 1 or bold[0][1] != latest_version:
            problems.append(f"Version History: bold rows {[b[1] for b in bold]}; only the latest row ({latest_version}) is bold")
        order = [as_tuple(r[1]) for r in rows]
        if order != sorted(order):
            problems.append("Version History rows are not in version order")
        stamps = {"playbook header Current Version": current.group(1) if current else None,
                  "tools/new_project.py PLAYBOOK_VERSION": code.group(1) if code else None}
        if WORD_COPY.is_file():
            footer = "".join(zipfile.ZipFile(WORD_COPY).read(n).decode("utf-8")
                             for n in zipfile.ZipFile(WORD_COPY).namelist() if n.startswith("word/footer"))
            found = re.search(r"v(\d+(?:\.\d+)+)", re.sub(r"<[^>]+>", "", footer))
            stamps["Quick Start Word footer"] = found.group(1) if found else None
        for where, value in stamps.items():
            if value != latest_version:
                problems.append(f"{where} is {value}; the latest Version History row is {latest_version}")
        if not updated or updated.group(1) != latest_date:
            problems.append(f"playbook header Last Updated is {updated.group(1) if updated else None}; "
                            f"the latest row is dated {latest_date}")

    # Tools copied into projects.
    sys.path.insert(0, "tools")
    import new_project                      # noqa: E402  (read its lists; nothing runs on import)
    on_disk = {p.name for p in Path("tools").glob("*.py")}
    for name in sorted(on_disk - NOT_COPIED - set(new_project.PROJECT_TOOLS)):
        problems.append(f"tools/{name} is not in new_project.py PROJECT_TOOLS; add it, or to NOT_COPIED here")
    for name in sorted(set(new_project.PROJECT_TOOLS) - on_disk):
        problems.append(f"new_project.py copies tools/{name}, which does not exist")

    # README tree and template use.
    tracked = subprocess.run(["git", "ls-files", "tools", "templates"], capture_output=True, text=True).stdout.split()
    readme = Path("README.md").read_text(encoding="utf-8")
    named = NEW_PROJECT.read_text(encoding="utf-8") + text
    for path in tracked:
        name = Path(path).name
        if name not in readme:
            problems.append(f"{path} is missing from the README repository tree")
        stem = name.replace("_template", "").split(".")[0]
        if path.startswith("templates/") and name not in named and stem not in named:
            problems.append(f"{path}: neither new_project.py nor the playbook names it")

    problems += dry_run_problems(new_project)

    for path in sorted(Path("templates/notebooks").glob("*.ipynb")):
        ids = [c.get("id") for c in json.loads(path.read_text(encoding="utf-8"))["cells"]]
        if None in ids or len(set(ids)) != len(ids):
            problems.append(f"{path}: {ids.count(None)} cell(s) without an id, "
                            f"{len(ids) - len(set(ids)) - max(ids.count(None) - 1, 0)} repeated")

    if problems:
        print(f"{len(problems)} item(s) to fix before the release:\n")
        for p in problems:
            print("  - " + p)
        return 1
    print(f"Release {rows[-1][1]} is consistent: version stamps, Last Updated, Version History, tools, README tree, templates and notebook cell ids.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
