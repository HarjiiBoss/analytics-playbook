#!/usr/bin/env python3
"""
check_published.py

Checks the figures quoted outside the project repositories against the projects themselves
(Playbook Part V → Published Surfaces). Run it from the playbook repository. It stays there:
new_project.py does not copy it into projects, because it works across all of them.

    python3 tools/check_published.py posts ~/analyst-knowledge-base/09-content
    python3 tools/check_published.py surfaces

It reads each project as published on GitHub (its main branch), so it needs an internet
connection and Git, and no local clones. Only the text files are downloaded, to a temporary folder.

posts: every carousel (carousels/<folder>/carousel.html) and every post with text in
content_calendar.xlsx whose Source column starts with a project's repository name or names a
carousel folder. A carousel's project is the one its last slide links to. It reports:

  FAIL  a figure in none of the project's public documents (README, executive summary, project
        page, docs/*.md, PROJECT_INFO.md);
  FAIL  a figure that may have been rounded twice (see check_figures.py);
  note  figures found only outside the README and executive summary.

  A correct figure that no document holds (a sum, or a value only in an output file) goes in
  .figures-allow in the content folder, one per line, with its calculation:
      £23,347    # P11 carousel: Potential loyalists + Need attention + Recent, low value

surfaces: the portfolio site card and the GitHub profile README section of every project with a
docs/published_surfaces.md. It reports:

  FAIL  missing: a figure in the Figures quoted column that is not on the page;
  FAIL  unsupported: a figure on the page that none of the project's documents holds;
  FAIL  the site's playbook card, or a count of check tools, behind this repository;
  warn  unlisted: a figure on the page that is not in the Figures quoted column.

What it cannot do: it checks that a figure exists in the project, not that the sentence around it
is right. Slides are uploaded as pictures: if carousel.html is edited and the slides are not
exported again, this cannot tell. Dashboards, the resume and posts already online are not read.

Exit code 0 when nothing fails, 1 otherwise. Nothing is changed.
"""

import argparse
import html
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_figures import TEXT_NUMBER, halfway, read_allow, text_numbers, visible_text   # noqa: E402
from check_twbx import NOT_FIGURES                                                       # noqa: E402
import new_project                                                                       # noqa: E402

OWNER = "HarjiiBoss"
SITE_REPO = "HarjiiBoss.github.io"
PROFILE_REPO = "HarjiiBoss"
DOMAIN = "taofeeksalami.com"
SURFACES = "published_surfaces.md"
UNITS = {"K": 1e3, "M": 1e6, "B": 1e9}
PLAYBOOK_REPO = "analytics-playbook"      # posts about it are about method, with made-up examples
# "1.67 million", "£1.67m" and "2bn" are written as 1.67M and 2B before figures are read.
LONG_UNITS = [(re.compile(rf"(?<=\d)\s?(?:{words})\b"), unit)
              for words, unit in (("million|mn|m", "M"), ("billion|bn", "B"), ("thousand|k", "K"))]
WORDS = {w: n for n, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}


# ----------------------------------------------------------------------------
# Reading the published projects
# ----------------------------------------------------------------------------

def download(repo, folder):
    """The text files of a repository's main branch, or None if it cannot be read."""
    target = folder / repo
    url = f"https://github.com/{OWNER}/{repo}.git"
    # Only the file list is downloaded first; sparse-checkout then fetches the matching files alone.
    steps = [["git", "clone", "--quiet", "--depth", "1", "--filter=blob:none", "--no-checkout", url, str(target)],
             ["git", "-C", str(target), "sparse-checkout", "set", "--no-cone", "/*.md", "/*.html", "/docs/*.md", "/docs/*.html"],
             ["git", "-C", str(target), "checkout", "--quiet"]]
    for step in steps:
        # Without a terminal prompt, a repository that is private or renamed fails instead of waiting for a password.
        if subprocess.run(step, capture_output=True, text=True, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}).returncode != 0:
            return None
    return target


def download_all(repos, folder):
    """{repo: folder} for each repository, several at a time; stops if one cannot be read."""
    with ThreadPoolExecutor(max_workers=6) as pool:
        found = dict(zip(repos, pool.map(lambda r: download(r, folder), repos)))
    lost = [r for r, path in found.items() if path is None]
    if lost:
        sys.exit(f"Could not read from GitHub: {', '.join(lost)}. Check the connection and the repository names.")
    return found


def numbers(text):
    """(shown, value, decimals, unit) for each figure in a text, without licences, versions and interval levels."""
    text = NOT_FIGURES.sub(" ", text)
    for words, unit in LONG_UNITS:
        text = words.sub(unit, text)
    return [(shown, value, decimals, unit) for shown, value, decimals, unit, _ in text_numbers(text)]


class Project:
    """The figures in a project's public documents, in two groups: summary documents and the rest."""

    def __init__(self, root):
        summary = [root / "README.md", root / "docs" / "executive_summary.md"]
        # The surfaces file repeats what the pages say, so it cannot support them.
        others = [p for p in [root / "PROJECT_INFO.md", *sorted((root / "docs").glob("*.*"))]
                  if p not in summary and p.name != SURFACES]
        self.summary = self.read(summary)
        self.others = self.read(others)

    @staticmethod
    def read(paths):
        return [n for p in paths if p.is_file() for n in numbers(visible_text(p))]

    def find(self, value, decimals, unit):
        """Where a figure is held: "summary", "other documents", "twice" or None."""
        twice = False
        for name, held in (("summary", self.summary), ("other documents", self.others)):
            for _, have, _, have_unit in held:
                match = same_figure(value, decimals, unit, have, have_unit)
                if match == "yes":
                    return name
                twice = twice or match == "twice"
        return "twice" if twice else None


def same_figure(value, decimals, unit, have, have_unit):
    """ "yes" when `have` is the figure or rounds to it, "twice" when it does so only by rounding a 5 again."""
    # 30% is not supported by a bare 30, which could count anything; 78.61 in a table column headed % is.
    if unit == "%" and have_unit not in ("%", "pp") and have == int(have):
        return "no"
    # 1.67M and 1,670,000 are the same amount, so both are compared in the figure's own unit.
    scaled = have * UNITS.get(have_unit, 1) / UNITS.get(unit, 1)
    if abs(scaled - value) < 1e-9:
        return "yes"
    half = halfway(scaled) if have_unit == unit else None
    if half and half[0] == decimals:
        return "twice" if round(value, decimals) in half[1:] else "no"
    return "yes" if round(scaled, decimals) == round(value, decimals) and scaled != int(scaled) else "no"


# ----------------------------------------------------------------------------
# posts
# ----------------------------------------------------------------------------

def calendar_posts(path):
    """(row, source, text) for each calendar row with text."""
    try:
        import openpyxl
    except ImportError:
        sys.exit("Reading the calendar needs openpyxl: pip install openpyxl")
    sheet = openpyxl.load_workbook(path, data_only=True, read_only=True)["Calendar"]
    rows = sheet.iter_rows(values_only=True)
    head = [str(c or "").strip() for c in next(rows)]
    wanted = {name: head.index(name) for name in ("Date", "Source", "LinkedIn post", "X post")}
    posts = []
    for number, row in enumerate(rows, start=2):
        text = "\n\n".join(str(row[wanted[k]]) for k in ("LinkedIn post", "X post") if row[wanted[k]])
        if text:
            posts.append((f"calendar row {number} ({str(row[wanted['Date']])[:10]})", str(row[wanted["Source"]] or ""), text))
    return posts


def check_posts(content):
    carousels = {}
    for path in sorted(content.glob("carousels/*/carousel.html")):
        raw = path.read_text(encoding="utf-8").replace("<wbr>", "")      # an invisible break inside a long link
        links = set(re.findall(rf"{re.escape(DOMAIN)}/([A-Za-z0-9_-]+)", raw))
        carousels[path.parent.name] = (path, links)
    calendar = content / "content_calendar.xlsx"
    posts = calendar_posts(calendar) if calendar.is_file() else []
    if not carousels and not posts:
        sys.exit(f"No carousels/*/carousel.html and no content_calendar.xlsx with posts in {content}")

    unclear = [name for name, (_, links) in carousels.items() if len(links) != 1]
    projects = {next(iter(links)) for _, links in carousels.values() if len(links) == 1}
    allow = read_allow(content)

    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        site = download_all([SITE_REPO], folder)[SITE_REPO]
        projects |= set(site_cards((site / "index.html").read_text(encoding="utf-8")))
        projects.discard(PLAYBOOK_REPO)
        items, general = [], 0
        for name, (path, links) in carousels.items():
            if len(links) == 1:
                items.append((f"carousel {name}", next(iter(links)), visible_text(path)))
        for label, source, text in posts:
            folder_named = next((n for n in carousels if f"carousels/{n}" in source and n not in unclear), None)
            repo = next((r for r in projects if source.startswith(r)), None)
            if folder_named:
                repo = next(iter(carousels[folder_named][1]))
            if repo:
                items.append((label, repo, text))
            else:
                general += 1
        roots = download_all(sorted({repo for _, repo, _ in items}), folder)
        held = {repo: Project(root) for repo, root in roots.items()}

    failures, elsewhere, allowed, checked = [], [], 0, 0
    for label, repo, text in items:
        outside = []
        for shown, value, decimals, unit in dict.fromkeys(numbers(text)):
            checked += 1
            where = held[repo].find(value, decimals, unit)
            if where == "summary":
                continue
            if where == "other documents":
                outside.append(shown)
            elif shown in allow or shown.lstrip("£$€₦") in allow:
                allowed += 1
            elif where == "twice":
                failures.append(f"{label}: {shown} may be rounded twice; round it again from the saved table of {repo}")
            else:
                failures.append(f"{label}: {shown} is in no public document of {repo}")
        if outside:
            elsewhere.append(f"{label}: {', '.join(outside)}")
    failures += [f"carousel {name}: its slides link to {len(carousels[name][1])} projects, so it was not checked" for name in unclear]

    print(f"Checked {checked} figures in {sum(l.startswith('carousel') for l, _, _ in items)} carousels and "
          f"{sum(l.startswith('calendar') for l, _, _ in items)} calendar posts.")
    print(f"Not checked: {general} post(s) whose Source is not a project. Allowed by .figures-allow: {allowed}.")
    if elsewhere:
        print(f"\nNot in the README or executive summary, but in the project's other public documents ({len(elsewhere)} posts):")
        for line in elsewhere:
            print("  " + line)
    return failures


# ----------------------------------------------------------------------------
# surfaces
# ----------------------------------------------------------------------------

def plain(raw):
    """The words and figures of an HTML block."""
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw.replace("<wbr>", ""))))


def site_cards(page):
    """{repository: card text} from the portfolio site. A card runs from its class to the next card or section end."""
    cards = {}
    for block in re.split(r'(?=<(?:a|div)[^>]*class="project-card")', page)[1:]:
        block = block.split("</section>")[0]
        link = re.search(rf"(?:{re.escape(DOMAIN)}|{OWNER.lower()}\.github\.io|github\.com/{OWNER})/([A-Za-z0-9_-]+)", block, re.I)
        if link:
            cards[link.group(1)] = plain(block)
    return cards


def profile_sections(readme):
    """{repository: section text} from the profile README: the section that links to the repository."""
    sections = {}
    for section in re.split(r"(?m)^#{2,4} ", readme):
        link = re.search(rf"\]\(https://github\.com/{OWNER}/([A-Za-z0-9_-]+)/?\)", section, re.I)
        if link and link.group(1) not in sections:
            sections[link.group(1)] = re.sub(r"\]\([^)]*\)", "]", section).replace("*", "")
    return sections


def quoted_figures(path):
    """{surface name: Figures quoted cell} from a project's published_surfaces.md."""
    cells = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(parts) >= 4:
            cells[parts[0]] = parts[2]
    return cells


def every_number(text):
    """The value of every number in a text, small whole numbers included."""
    return {float(m.group(2).replace(",", "") + (m.group(3) or "")) for m in TEXT_NUMBER.finditer(text)}


def playbook_card(card, profile):
    """Problems with what the site and the profile README say about this playbook."""
    tools = sum(name.startswith("check_") for name in new_project.PROJECT_TOOLS)
    problems = []
    version = re.search(r"\bv(\d+\.\d+\.\d+)\b", card)
    if not version or version.group(1) != new_project.PLAYBOOK_VERSION:
        problems.append(f"portfolio site, playbook card: shows v{version.group(1) if version else '?'}; "
                        f"the playbook is at v{new_project.PLAYBOOK_VERSION}")
    for where, text in (("portfolio site, playbook card", card), ("GitHub profile README", profile)):
        for said in re.findall(r"\b(\w+)\s+(?:Python\s+)?check tools\b", text, re.I):
            count = int(said) if said.isdigit() else WORDS.get(said.lower())
            if count is not None and count != tools:
                problems.append(f"{where}: says {said} check tools; new projects get {tools}")
    modules = re.search(r"\b(\d+)\s+Domain modules", card)
    if modules and int(modules.group(1)) != len(new_project.read_modules()):
        problems.append(f"portfolio site, playbook card: says {modules.group(1)} modules; "
                        f"the playbook has {len(new_project.read_modules())}")
    return problems


def check_surfaces():
    failures, warnings, compared = [], [], 0
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        shared = download_all([SITE_REPO, PROFILE_REPO], folder)
        cards = site_cards((shared[SITE_REPO] / "index.html").read_text(encoding="utf-8"))
        readme = (shared[PROFILE_REPO] / "README.md").read_text(encoding="utf-8")
        sections = profile_sections(readme)
        playbook = cards.pop(PLAYBOOK_REPO, "")
        sections.pop(PLAYBOOK_REPO, None)

        roots = download_all(sorted(set(cards) | set(sections)), folder)
        for repo, root in roots.items():
            listed = root / "docs" / SURFACES
            if not listed.is_file():
                warnings.append(f"{repo}: no docs/{SURFACES}, so its figures were not compared")
                continue
            project, cells = Project(root), quoted_figures(listed)
            for surface, name, pages in (("Portfolio site card", "site card", cards), ("GitHub profile README", "profile README", sections)):
                quoted, page = cells.get(surface), pages.get(repo)
                if quoted is None and page is None:
                    continue
                if quoted is None or page is None:
                    failures.append(f"{repo}, {name}: " + ("on the page, but has no row in " + SURFACES if quoted is None
                                                           else "has a row in " + SURFACES + ", but was not found on the page"))
                    continue
                compared += 1
                on_page = dict.fromkeys(numbers(page))
                # Every number on the page counts here, small whole ones included ("5 priority markets").
                every = every_number(page)
                in_list = every_number(quoted)          # "59–78%" lists 59 as well as 78
                missing = [s for s, value, _, _ in dict.fromkeys(numbers(quoted)) if value not in every]
                unlisted = [s for s, value, _, _ in on_page if value not in in_list]
                unsupported = [s for s, value, decimals, unit in on_page if project.find(value, decimals, unit) is None]
                twice = [s for s, value, decimals, unit in on_page if project.find(value, decimals, unit) == "twice"]
                for label, figures in (("listed but not on the page", missing), ("on the page but in none of the project's documents", unsupported),
                                       ("may be rounded twice", twice)):
                    if figures:
                        failures.append(f"{repo}, {name}: {label}: {', '.join(figures)}")
                if unlisted:
                    warnings.append(f"{repo}, {name}: on the page but not listed: {', '.join(unlisted)}")
        failures += playbook_card(playbook, readme)

    print(f"Compared {compared} pages of {len(roots)} projects with their {SURFACES}.")
    if warnings:
        print(f"\nTo add to the project's list, or to leave out on purpose ({len(warnings)}):")
        for line in warnings:
            print("  " + line)
    return failures


def main():
    p = argparse.ArgumentParser(description="Check figures quoted outside the project repositories.")
    commands = p.add_subparsers(dest="command", required=True)
    posts = commands.add_parser("posts", help="Carousels and calendar posts against their projects")
    posts.add_argument("folder", type=Path, help="The content folder, e.g. ~/analyst-knowledge-base/09-content")
    commands.add_parser("surfaces", help="Portfolio site cards and profile README against published_surfaces.md")
    args = p.parse_args()

    if args.command == "posts":
        folder = args.folder.expanduser()
        if not folder.is_dir():
            sys.exit(f"Folder not found: {folder}")
        failures = check_posts(folder)
    else:
        failures = check_surfaces()

    if failures:
        print(f"\nTo fix ({len(failures)}):")
        for line in failures:
            print("  " + line)
        return 1
    print("\nNothing to fix.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
