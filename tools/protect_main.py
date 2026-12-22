#!/usr/bin/env python3
"""
protect_main.py

Installs a small Git hook that refuses a commit made directly on main (Playbook Part V →
Branching Strategy). Without it, a skipped `git switch -c` is noticed only when the push fails,
and the commit then has to be moved off main by hand.

    python3 ~/analytics-playbook/tools/protect_main.py                # the repository you are in
    python3 ~/analytics-playbook/tools/protect_main.py ~/a ~/b        # the repositories named
    python3 ~/analytics-playbook/tools/protect_main.py --all          # every repository of yours
    python3 ~/analytics-playbook/tools/protect_main.py --all --list   # only list them, change nothing
    python3 ~/analytics-playbook/tools/protect_main.py --remove ~/a   # take the hook out again

--all looks in the home folder, two levels down, for repositories whose origin on GitHub belongs to
OWNER. Others (a team's repository, a tool cloned from someone else) are listed and left alone.

It stays in the playbook: a hook lives in a clone's .git folder and is never pushed, so run this
once in every new clone. new_project.py does it for the projects it creates.

The hook is a commit-msg hook, not a pre-commit one, for two reasons: it leaves the hooks that
`pre-commit install` writes alone, and `pre-commit run --all-files`, which GitHub also runs on
main after a merge, does not run it.

What still works on main: the first commit of a new repository, `git pull` when main has no
commits of its own, sync_main.py, and merges made on GitHub. `git commit --no-verify` skips the
hook in an emergency.

It never replaces a commit-msg hook that something else wrote, and it stops if the repository's
hooks are kept in a shared folder (core.hooksPath), where the hook would reach other repositories.

Exit code 0 when every repository is protected (or was only listed), 1 otherwise.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

OWNER = "HarjiiBoss"
MARKER = "Written by protect_main.py"
# Folders of the home folder that --all does not open: they hold no projects, and macOS asks for
# permission before a program reads some of them.
SKIP = {"Applications", "Desktop", "Documents", "Downloads", "Library", "Movies", "Music",
        "Pictures", "Public"}

HOOK = f"""#!/bin/sh
# {MARKER} (analytics-playbook): refuses a commit made directly on main.
git rev-parse --quiet --verify HEAD >/dev/null || exit 0    # the first commit has to be on main
branch=$(git symbolic-ref --quiet --short HEAD)             # empty during a rebase
case "$branch" in
  main|master)
    echo "Stopped: you are on $branch, so nothing was committed. Your changes are still here." >&2
    echo "Run:  git switch -c <branch-name>   then the same git commit again." >&2
    exit 1 ;;
esac
"""


def git(folder, *args):
    """The output of a git command run in a folder, or None when it fails."""
    result = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def hook_path(folder):
    """Where Git looks for the commit-msg hook. It asks Git, so a linked worktree works too."""
    return Path(folder, git(folder, "rev-parse", "--git-path", "hooks/commit-msg"))


def install(folder):
    """Write the hook. Returns (ok, what happened)."""
    if git(folder, "rev-parse", "--git-dir") is None:
        return False, "not a Git repository"
    if git(folder, "config", "core.hooksPath"):
        return False, "not changed: its hooks are in a shared folder (git config core.hooksPath)"
    path = hook_path(folder)
    before = path.read_text(encoding="utf-8", errors="ignore") if path.exists() else None
    if before is not None and MARKER not in before:
        return False, "not changed: it already has a commit-msg hook from something else"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HOOK, encoding="utf-8")
    path.chmod(0o755)                       # Git ignores a hook that is not executable
    return True, "protected" if before is None else "already protected"


def remove(folder):
    """Delete the hook if this tool wrote it. Returns (ok, what happened)."""
    if git(folder, "rev-parse", "--git-dir") is None:
        return False, "not a Git repository"
    path = hook_path(folder)
    if not path.exists() or MARKER not in path.read_text(encoding="utf-8", errors="ignore"):
        return True, "had no hook from this tool"
    path.unlink()
    return True, "hook removed"


def find_repositories(home):
    """(yours, others): repositories one or two levels below the home folder."""
    yours, others = [], []

    def folders(parent):
        try:
            return sorted(p for p in parent.iterdir()
                          if p.is_dir() and not p.is_symlink() and not p.name.startswith("."))
        except PermissionError:
            return []

    for first in folders(home):
        if first.name in SKIP:
            continue
        for folder in [first] if (first / ".git").exists() else folders(first):
            if (folder / ".git").exists():
                origin = git(folder, "remote", "get-url", "origin") or ""
                # https://github.com/OWNER/name.git or git@github.com:OWNER/name.git
                mine = re.search(r"github\.com[:/]" + re.escape(OWNER) + "/", origin, re.I)
                (yours if mine else others).append(folder)
    return yours, others


def main():
    parser = argparse.ArgumentParser(description="Refuse commits made directly on main.")
    parser.add_argument("folders", nargs="*", type=Path, help="repositories (default: the current one)")
    parser.add_argument("--all", action="store_true", help="every repository of yours in the home folder")
    parser.add_argument("--list", action="store_true", help="with --all: list them and change nothing")
    parser.add_argument("--remove", action="store_true", help="take the hook out")
    args = parser.parse_args()
    if args.all and args.folders:
        parser.error("name the repositories or use --all, not both")
    if args.list and not args.all:
        parser.error("--list goes with --all")

    others = []
    folders = args.folders or [Path.cwd()]
    if args.all:
        folders, others = find_repositories(Path.home())

    failed = 0
    for folder in folders:
        if args.list:
            print(f"  {folder}")
            continue
        ok, what = (remove if args.remove else install)(folder)
        failed += not ok
        print(f"  {'ok  ' if ok else 'FAIL'}  {folder}: {what}")
    if others:
        print(f"\nLeft alone, because origin is not {OWNER} on GitHub (name one to include it):")
        for folder in others:
            print(f"  {folder}")
    noun = "repository" if len(folders) == 1 else "repositories"
    print(f"\n{len(folders)} {noun} {'found' if args.list else 'handled'}, {failed} with a problem.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
