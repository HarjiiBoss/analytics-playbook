#!/usr/bin/env python3
"""
new_project.py

Creates a new analytics project that follows the Data Analysis Playbook (the version in
PLAYBOOK_VERSION below).

The tool lives in the analytics-playbook repository and reads the templates from
that repository's templates/ folder, so the playbook, the templates and the tool
are always the same version.

What it does, in order:
  1. Builds the folder structure from Part V (Repository Standards).
  2. Fills the templates with the project details and writes them into the project,
     including the first notebook with its header filled in.
  3. With --data: checks the dataset's checksums, copies its SOURCE.txt and SHA256SUMS.txt
     into data/raw/ (these are committed) and links the data files there (these are not).
     With --source bigquery (data that stays in BigQuery): adds the BigQuery packages,
     the BigQuery settings in .env.example, a SOURCE.txt to fill in, and the Warehouse
     Snapshot Check in the loading notebook in place of the checksum check.
     With --sql-engine duckdb: adds the DuckDB package, and to the loading notebook the code
     that runs the SQL file step by step and checks dates inside the database.
  4. Copies the playbook's check tools, sync_main.py and profile_data.py into tools/, and writes
     .pre-commit-config.yaml and .github/workflows/checks.yml, so the checks travel with the
     project, and run on GitHub after every push, without needing this repository.
  5. Initialises Git, installs the pre-commit hooks if pre-commit is available, and makes the
     first commit on main. Then adds the hook that refuses any later commit on main
     (protect_main.py, which stays in this repository).
  6. Creates the GitHub repository and pushes main (needs the GitHub CLI, `gh`, logged in).
  7. Switches to a phase-0-scoping branch, so no work happens on main (Branching Strategy).
  With --module: adds that Project-Type Module's items to each phase document's Exit Checklist,
     read from the playbook itself, so the module's checks are ticked off like any other box.

Examples:
  python3 tools/new_project.py --dry-run --title "GA4 Ecommerce Funnel"
  python3 tools/new_project.py --title "GA4 Ecommerce Funnel" --industry "Ecommerce" \
      --domain "Web Analytics" --visibility private
  python3 tools/new_project.py --title "Online Retail CRM Analysis" --domain "CRM Analytics" \
      --data ~/datasets/online-retail-ii --sql-engine duckdb
  python3 tools/new_project.py --title "GA4 E-Commerce Funnel & Retention Analysis" \
      --slug ga4-ecommerce-funnel-analysis --domain "Product Analytics" --source bigquery
  python3 tools/new_project.py --title "Freddie Mac Credit Risk" --domain "Credit Risk" --module credit-risk
  python3 tools/new_project.py --list-modules

Always run with --dry-run first. It prints everything it would do and changes nothing.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import protect_main   # noqa: E402  (its install() adds the hook to the new project)

PLAYBOOK_VERSION = "3.24.0"
DEFAULT_AUTHOR = "Taofeek Salami"
FIRST_BRANCH = "phase-0-scoping"
COMMIT_MESSAGE = "docs: initialise project scaffold from Playbook v" + PLAYBOOK_VERSION
NOT_SET = "To be defined in Phase 0"

# The repository root is one folder above tools/, and the templates sit in templates/.
PLAYBOOK_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATES = PLAYBOOK_ROOT / "templates"

# Projects are created outside the playbook repository by default, so a project
# can never end up nested inside another Git repository.
DEFAULT_PARENT_DIR = Path.home() / "projects"

# Dataset Library (Playbook Phase 1 → Dataset Library): each source has its own folder
# under ~/datasets/ holding the data, a SOURCE.txt note and a SHA256SUMS.txt file.
# The two provenance files are copied into the project and committed; the data files
# are linked, never copied or committed (data/raw/* is in .gitignore).
PROVENANCE_FILES = ["SOURCE.txt", "SHA256SUMS.txt"]

# Data that stays in a warehouse (Playbook Phase 1 → Data Provenance) has no file to
# checksum. --source bigquery sets the project up for it: the client packages, the
# settings the loading notebook reads from .env, and a SOURCE.txt to fill in. The
# notebook's Warehouse Snapshot Check writes data/raw/WAREHOUSE_SNAPSHOT.csv on its first run.
SOURCES = ["files", "bigquery"]
BIGQUERY_PACKAGES = ["google-cloud-bigquery", "db-dtypes", "google-cloud-bigquery-storage"]
BIGQUERY_ENV = """
# BigQuery (new_project.py --source bigquery)
GCP_PROJECT_ID=your-gcp-project-id
BQ_SOURCE_DATASET=bigquery-public-data.dataset_name
# Each query fails instead of scanning more than this many bytes (1 GB)
BQ_MAX_BYTES_BILLED=1000000000
"""
BIGQUERY_SOURCE_TXT = """Source:        """ + NOT_SET + """  (project.dataset, e.g. bigquery-public-data.<dataset>)
Publisher:     """ + NOT_SET + """
Terms of use:  """ + NOT_SET + """  (link to the dataset's terms or licence)
Accessed:      """ + NOT_SET + """  (date of the first query)
Coverage:      """ + NOT_SET + """  (tables and date range used)
Snapshot:      data/raw/WAREHOUSE_SNAPSHOT.csv, written by the loading notebook on its first run
"""
# SQL engines with their own notebook cells (Playbook Part V → SQL in Steps). An engine is added
# here once a finished project has used it with SQL steps; for any other, install its package
# with --extra-packages. {engine: packages}
SQL_ENGINES = {"duckdb": ["duckdb"]}
SQL_ENGINE_EXAMPLE = {
    "duckdb": ("-- DuckDB: the notebook opens data/processed/{{DATABASE_FILE}}; there is no USE.\n"
               "-- The notebook runs the numbered steps below, and nothing above the first one."),
}
# Added to .gitignore after the provenance-file lines: the snapshot is committed in place of a checksum.
BIGQUERY_GITIGNORE = "!data/raw/WAREHOUSE_SNAPSHOT.csv\n"

# Tools copied from this repository's tools/ into each project's tools/. The
# pre-commit hooks call them there. A project keeps the version it was created with;
# to update one, copy the newer file across in its own pull request.
PROJECT_TOOLS = ["check_figures.py", "check_notebooks.py", "check_publication.py", "check_phase.py",
                 "check_charts.py", "check_twbx.py", "sync_main.py", "profile_data.py"]

# Private learning notes (Playbook Part V → Public and Private Content) live in the private
# analyst-knowledge-base repository (formerly financial-model-foundation), one file per project, made from its _template.md.
# They are never written into the project repository.
DEFAULT_NOTES_DIR = Path.home() / "analyst-knowledge-base" / "08-learning-notes"

# Folders from the playbook's repository structure, plus assets/ and reports/
# which the README template lists.
FOLDERS = [
    "assets",
    "data/raw",
    "data/processed",
    "docs",
    "notebooks",
    "outputs",
    "reports",
    "sql",
    "tableau",
]

# Each entry: (accepted template file names, output path inside the project).
# Template names are matched ignoring upper/lower case, anywhere under templates/.
DOCUMENTS = [
    (["README_template.md"], "README.md"),
    (["PROJECT_INFO_template.md"], "PROJECT_INFO.md"),
    (["LICENSE", "LICENSE.md", "LICENSE.txt"], "LICENSE"),
    ([".gitignore", "gitignore"], ".gitignore"),
    ([".env.example", "env.example"], ".env.example"),
    (["requirements.txt"], "requirements.txt"),
    (["figures-allow", ".figures-allow"], ".figures-allow"),
    (["pull_request_template.md"], ".github/pull_request_template.md"),
    (["pre-commit-config.yaml", ".pre-commit-config.yaml"], ".pre-commit-config.yaml"),
    (["github-checks.yml"], ".github/workflows/checks.yml"),
    (["documentation_index_template.md"], "docs/documentation_index.md"),
    (["data_dictionary_template.md"], "docs/data_dictionary.md"),
    (["project_glossary_template.md"], "docs/project_glossary.md"),
    (["assumption_register_template.md"], "docs/assumption_register.md"),
    (["cleaning_log_template.md"], "docs/cleaning_log.md"),
    (["security_notes_template.md"], "docs/security_notes.md"),
    (["tableau_blueprint_template.md"], "docs/tableau_blueprint.md"),
    (["house_style_template.md"], "docs/house_style.md"),
    (["executive_summary_template.md"], "docs/executive_summary.md"),
    (["presentation_notes_template.md"], "docs/presentation_notes.md"),
    (["published_surfaces_template.md"], "docs/published_surfaces.md"),
    (["charts_template.md"], "docs/charts.md"),
    (["phase_00_setup_template.md"], "docs/phase_00_setup.md"),
    (["phase_01_data_preparation_template.md"], "docs/phase_01_data_preparation.md"),
    (["phase_02_business_analysis_template.md"], "docs/phase_02_business_analysis.md"),
    (["phase_03_method_selection_template.md"], "docs/phase_03_method_selection.md"),
    (["phase_04_advanced_analysis_template.md"], "docs/phase_04_advanced_analysis.md"),
    (["phase_05_reporting_template.md"], "docs/phase_05_reporting.md"),
]

# Values filled in later phases. Used only where a template asks for them.
LATER_VALUES = {
    "DASHBOARD_NAME": "To be defined in Phase 5",
    "AUDIENCE": "To be defined in Phase 5",
}

# SQL stubs built from sql_template.sql: (file, phase number, phase name, phase title, purpose)
SQL_STUBS = [
    ("00_setup.sql", "00", "setup",
     "Phase 0 - Scoping & Project Setup", "Create the database or dataset and any required tables."),
    ("01_data_preparation.sql", "01", "data_preparation",
     "Phase 1 - Data Loading, Cleaning & Exploration", "Profile, clean and validate the raw data."),
    ("02_business_analysis.sql", "02", "business_analysis",
     "Phase 2 - Business Analysis", "Answer the descriptive business questions."),
]

# Project-Type Modules (Playbook Part II): each is a "## <Name>, from Project N" section of the
# playbook with "**Phase N**" groups of bullets. --module copies one module's bullets into the
# Exit Checklist of each phase document as unticked boxes. They are read from the playbook at
# run time, so a module edited in the playbook reaches the next project without changing this tool.
PLAYBOOK_FILE = PLAYBOOK_ROOT / "playbook" / "DATA_ANALYSIS_PLAYBOOK.md"
PHASE_DOCS = {0: "docs/phase_00_setup.md", 1: "docs/phase_01_data_preparation.md",
              2: "docs/phase_02_business_analysis.md", 3: "docs/phase_03_method_selection.md",
              4: "docs/phase_04_advanced_analysis.md", 5: "docs/phase_05_reporting.md"}

# Notebook stub built from notebook_template.ipynb: (file, phase title, purpose heading)
NOTEBOOK_STUB = ("01_data_loading.ipynb",
                 "1 — Data Loading, Cleaning & Exploration",
                 "Load Raw Data")


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------

def slugify(text):
    """'Cookie Cats A/B Test' -> 'cookie-cats-ab-test'"""
    text = re.sub(r"\ba/b\b", "ab", text, flags=re.IGNORECASE)
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def ask(label, given, default, interactive):
    """Use the command-line value if given, otherwise ask, otherwise fall back to the default."""
    if given:
        return given
    if not interactive:
        if default is None:
            sys.exit("Missing required value: " + label)
        return default
    suffix = " [" + default + "]" if default else ""
    answer = input(label + suffix + ": ").strip()
    if answer:
        return answer
    if default is None:
        sys.exit("Missing required value: " + label)
    return default


def render(text, values):
    """Replace every {{NAME}} with its value."""
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def index_templates(templates_dir):
    """Map lower-case file name -> path for every file under templates/, subfolders included.
    Stops if two files share a name, since the script could not tell which one to use."""
    found = {}
    for path in sorted(templates_dir.rglob("*")):
        if not path.is_file():
            continue
        key = path.name.lower()
        if key in found:
            sys.exit("Two templates share the name " + path.name + ":\n  " + str(found[key])
                     + "\n  " + str(path) + "\nRename or remove one.")
        found[key] = path
    return found


def find_template(index, accepted_names):
    for name in accepted_names:
        if name.lower() in index:
            return index[name.lower()]
    return None


def read_modules(playbook_file=PLAYBOOK_FILE):
    """{slug: {"name", "phases": {N: [item, ...]}}} from the playbook's Project-Type Modules.
    The slug is the name before any bracket or comma, in lower case with hyphens:
    "Credit Risk, from Project 8" -> credit-risk.
    A module's "Method detail" line is not read: it points to a private repository, which readers of a
    public project cannot open."""
    if not playbook_file.is_file():
        return {}
    text = playbook_file.read_text(encoding="utf-8")
    start = text.find("\n# Project-Type Modules")
    if start == -1:
        return {}
    end = text.find("\n# ", start + 1)
    section = text[start:end if end != -1 else len(text)]
    modules = {}
    for block in re.split(r"\n(?=## )", section)[1:]:
        heading, _, body = block.partition("\n")
        name = heading[3:].split(", from Project")[0].strip()
        slug = slugify(re.split(r"[(,]", name)[0])
        phases, current = {}, None
        for line in body.splitlines():
            group = re.match(r"\*\*Phase (\d)\*\*", line.strip())
            if group:
                current = int(group.group(1))
            elif current is not None and line.startswith("- "):
                phases.setdefault(current, []).append(line[2:].strip())
        modules[slug] = {"name": name, "phases": phases}
    return modules


def add_module(files, module, warnings):
    """Insert the module's items into each phase document, at the end of its Exit Checklist."""
    for phase, items in sorted(module["phases"].items()):
        doc = PHASE_DOCS.get(phase)
        if doc not in files:
            warnings.append("No " + str(doc) + " for the " + module["name"] + " module's Phase " + str(phase) + " items.")
            continue
        block = ("\n## " + module["name"] + " module\n\n"
                 + "\n".join("- [ ] " + item for item in items))
        # The Exit Checklist ends where "---" and "# Phase Outcome" follow; the block goes just before.
        match = re.search(r"\n+---\s*\n+# Phase Outcome", files[doc])
        if not match:
            warnings.append(doc + ": no Exit Checklist end found; the " + module["name"] + " items were not added.")
            continue
        files[doc] = files[doc][:match.start()] + "\n" + block + files[doc][match.start():]


def render_notebook(text, values, source="files", engine="none"):
    """Fill placeholders cell by cell, so a value containing quotes cannot break the JSON.
    Cells marked for a data source (metadata playbook_source) or a SQL engine (playbook_engine;
    "none" for a project without one) are kept only for that source or engine."""
    notebook = json.loads(text)
    notebook["cells"] = [c for c in notebook["cells"]
                         if c.get("metadata", {}).get("playbook_source", source) == source
                         and c.get("metadata", {}).get("playbook_engine", engine) == engine]
    for cell in notebook["cells"]:
        cell.get("metadata", {}).pop("playbook_source", None)
        cell.get("metadata", {}).pop("playbook_engine", None)
        source = "".join(cell["source"])
        cell["source"] = render(source, values).splitlines(True)
    return json.dumps(notebook, indent=1, ensure_ascii=False) + "\n"


def run(cmd, cwd, dry_run):
    print("  $ " + shlex.join(cmd))
    if dry_run:
        return True
    result = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True)
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip()
        print("    FAILED: " + message)
        return False
    return True


def inside_git_repo(path):
    """True if path, or any folder above it, is already a Git repository."""
    for folder in [path] + list(path.parents):
        if (folder / ".git").exists():
            return folder
    return None


def sha256(path):
    """SHA-256 of a file, read in 1 MB blocks so multi-gigabyte files do not fill memory."""
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def check_dataset(data_dir):
    """Stop unless the dataset folder has both provenance files and every checksum matches.
    Returns the top-level entries to link into data/raw/ (data files or folders of them)."""
    missing = [name for name in PROVENANCE_FILES if not (data_dir / name).is_file()]
    if missing:
        sys.exit("Dataset folder " + str(data_dir) + " is missing " + " and ".join(missing)
                 + ".\nRecord the provenance files at download first (Playbook Phase 1 → Dataset Library).")

    print("\nDataset")
    print("  " + str(data_dir))
    # Each line of SHA256SUMS.txt is "<checksum>  <path relative to the dataset folder>",
    # the format written by `shasum -a 256`.
    lines = [l for l in (data_dir / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        sys.exit("SHA256SUMS.txt in " + str(data_dir) + " is empty.")
    for line in lines:
        expected, name = line.split(maxsplit=1)
        name = name.lstrip("*")            # shasum marks binary mode with a leading *
        path = data_dir / name
        if not path.is_file():
            sys.exit("Listed in SHA256SUMS.txt but not found: " + str(path))
        actual = sha256(path)
        if actual != expected.lower():
            sys.exit("Checksum differs for " + name + "\n  recorded " + expected + "\n  found    " + actual
                     + "\nThe file has changed since it was documented. Find out why before using it.")
        print("  checksum OK  " + name)

    # Link every top-level entry except the provenance files and hidden files (.DS_Store).
    return sorted(p for p in data_dir.iterdir()
                  if p.name not in PROVENANCE_FILES and not p.name.startswith("."))


def link_dataset(project_dir, data_dir, entries, dry_run):
    """Copy the provenance files into data/raw/ and link the data there, so notebooks read
    data/raw/<file> on every machine and no path to ~/datasets is written into the code."""
    raw = project_dir / "data" / "raw"
    print("\nData (data/raw/)")
    for name in PROVENANCE_FILES:
        print("  copy  " + name + "  (committed)")
        if not dry_run:
            shutil.copy2(data_dir / name, raw / name)
    for entry in entries:
        print("  link  " + entry.name + " -> " + str(entry) + "  (ignored by Git)")
        if not dry_run:
            os.symlink(entry, raw / entry.name)


# ----------------------------------------------------------------------------
# Main steps
# ----------------------------------------------------------------------------

def parse_args():
    p = argparse.ArgumentParser(description="Scaffold a project from the Data Analysis Playbook.")
    p.add_argument("--title", help="Project title, e.g. 'Cookie Cats A/B Test'")
    p.add_argument("--slug", help="Repository name. Default: built from the title")
    p.add_argument("--industry")
    p.add_argument("--domain", help="Analytics domain, e.g. 'Product Analytics'")
    p.add_argument("--type", dest="project_type", help="Default: Portfolio Project")
    p.add_argument("--business-question")
    p.add_argument("--business-problem")
    p.add_argument("--author", default=DEFAULT_AUTHOR)
    p.add_argument("--templates", default=str(DEFAULT_TEMPLATES),
                   help="Folder holding the templates. Default: the playbook repository's templates/")
    p.add_argument("--parent-dir", default=str(DEFAULT_PARENT_DIR),
                   help="Where the project folder is created. Default: ~/projects")
    p.add_argument("--visibility", choices=["private", "public"], default="private",
                   help="GitHub repo visibility. Default: private")
    p.add_argument("--no-github", action="store_true", help="Skip creating the GitHub repository")
    p.add_argument("--data", help="Dataset folder in the Dataset Library, e.g. ~/datasets/olist. "
                                   "Must hold SOURCE.txt and SHA256SUMS.txt")
    p.add_argument("--source", choices=SOURCES, default="files",
                   help="Where the data lives. files (default): downloaded files, checked by checksum. "
                        "bigquery: tables queried in BigQuery, checked against a table snapshot")
    p.add_argument("--sql-engine", choices=sorted(SQL_ENGINES),
                   help="SQL engine for downloaded files: adds its package, and to the loading notebook the "
                        "code that runs the SQL file step by step and checks dates in SQL")
    p.add_argument("--notes-dir", default=str(DEFAULT_NOTES_DIR),
                   help="Private learning-notes folder (outside the project). Default: "
                        "~/analyst-knowledge-base/08-learning-notes")
    p.add_argument("--extra-packages", default="",
                   help="Comma-separated extra packages for requirements.txt")
    p.add_argument("--module", action="append", default=[],
                   help="Project-Type Module whose items go into the phase Exit Checklists "
                        "(repeat for more than one). See --list-modules")
    p.add_argument("--list-modules", action="store_true", help="List the modules in the playbook, then stop")
    p.add_argument("--dry-run", action="store_true", help="Show what would happen, change nothing")
    return p.parse_args()


def collect_details(args):
    interactive = sys.stdin.isatty()
    title = ask("Project title", args.title, None, interactive)
    slug = args.slug or slugify(title)
    return {
        "PROJECT_TITLE": title,
        "PROJECT_SLUG": slug,
        "INDUSTRY": ask("Industry", args.industry, NOT_SET, interactive),
        "DOMAIN": ask("Analytics domain", args.domain, NOT_SET, interactive),
        "PROJECT_TYPE": ask("Project type", args.project_type, "Portfolio Project", interactive),
        "BUSINESS_QUESTION": ask("Primary business question", args.business_question, NOT_SET, interactive),
        "BUSINESS_PROBLEM": ask("Business problem", args.business_problem, NOT_SET, interactive),
        "AUTHOR": args.author,
    }


# Text filled into the templates according to --source.
SOURCE_TEXT = {
    "files": {
        # Engine-neutral: MySQL selects a database with USE; PostgreSQL and DuckDB have no USE.
        "SQL_ENVIRONMENT_EXAMPLE": ("-- MySQL: USE database_name;\n"
                                    "-- PostgreSQL: connect to the database; there is no USE.\n"
                                    "-- DuckDB: the database file is opened from Python; there is no USE."),
        "PROVENANCE_FILES": "data/raw/SOURCE.txt and data/raw/SHA256SUMS.txt",
        # Phase 1 Provenance table and its exit-checklist line (Playbook Phase 1 → Data Provenance)
        "PROVENANCE_TABLE": ("| File | Licence | Original Publisher | SHA-256 Checksum | Download Date | Row Count |\n"
                             "|------|---------|--------------------|------------------|---------------|-----------|\n"
                             "| | | | | | |\n\n"
                             "<!-- The loading notebook stops if the checksum differs (Playbook Phase 1 → Data Provenance). -->"),
        "PROVENANCE_CHECK": "- [ ] Checksum recorded and checked by the loading notebook",
    },
    "bigquery": {
        # BigQuery has no USE statement; every table is named in full.
        "SQL_ENVIRONMENT_EXAMPLE": ("-- BigQuery has no USE statement: name every table in full, e.g.\n"
                                    "-- FROM `bigquery-public-data.dataset_name.table_name`"),
        "PROVENANCE_FILES": "data/raw/SOURCE.txt and data/raw/WAREHOUSE_SNAPSHOT.csv",
        # No file to checksum: the source tables are recorded as a snapshot instead.
        "PROVENANCE_TABLE": ("| Source tables | Licence | Publisher | Snapshot file | Accessed | Tables and rows |\n"
                             "|---------------|---------|-----------|---------------|----------|-----------------|\n"
                             "| | | | `data/raw/WAREHOUSE_SNAPSHOT.csv` | | |\n\n"
                             "<!-- The loading notebook stops if a source table is added, removed or changes row count "
                             "compared with the snapshot (Playbook Phase 1 → Data Provenance). -->"),
        "PROVENANCE_CHECK": "- [ ] Warehouse snapshot recorded and checked by the loading notebook",
    },
}


def build_values(details):
    today = datetime.date.today().isoformat()
    values = dict(details)
    # The templates use both names for the same thing.
    values["ANALYTICS_DOMAIN"] = details["DOMAIN"]
    values["DATE_CREATED"] = today
    values["LAST_UPDATED"] = today
    values["DATE"] = today
    values["PLAYBOOK_VERSION"] = PLAYBOOK_VERSION
    values["DATABASE_FILE"] = details["PROJECT_SLUG"].replace("-", "_") + ".duckdb"
    values.update(LATER_VALUES)
    return values


def build_files(index, values, extra_packages, warnings, source="files", engine=None):
    """Return {output path: file text}. Nothing is written here."""
    # Template text that differs by data source (the SQL environment example, the
    # provenance files named in PROJECT_INFO, and the Phase 1 Provenance table and
    # checklist line), filled into {{...}} placeholders.
    values = dict(values)
    values.update(SOURCE_TEXT[source])
    if source == "bigquery":
        extra_packages = ",".join(BIGQUERY_PACKAGES + [extra_packages])
    if engine:
        extra_packages = ",".join(SQL_ENGINES[engine] + [extra_packages])
        values["SQL_ENVIRONMENT_EXAMPLE"] = render(SQL_ENGINE_EXAMPLE[engine], values)
    files = {}

    for names, output in DOCUMENTS:
        template = find_template(index, names)
        if template is None:
            warnings.append("No template found for " + output + " (looked for: " + ", ".join(names) + "). Skipped.")
            continue
        text = template.read_text(encoding="utf-8")
        files[output] = render(text, values)

    # Extra packages are added after the template's list, skipping any already there.
    if "requirements.txt" in files:
        listed = files["requirements.txt"].split()
        extras = [p.strip() for p in extra_packages.split(",") if p.strip() and p.strip() not in listed]
        if extras:
            files["requirements.txt"] = files["requirements.txt"].rstrip("\n") + "\n" + "\n".join(extras) + "\n"

    if source == "bigquery":
        if ".env.example" in files:
            files[".env.example"] = files[".env.example"].rstrip("\n") + "\n" + BIGQUERY_ENV
        files["data/raw/SOURCE.txt"] = render(BIGQUERY_SOURCE_TXT, values)
        if ".gitignore" in files:
            anchor = "!data/raw/SHA256SUMS.txt\n"
            text = files[".gitignore"]
            files[".gitignore"] = (text.replace(anchor, anchor + BIGQUERY_GITIGNORE, 1) if anchor in text
                                   else text.rstrip("\n") + "\n" + BIGQUERY_GITIGNORE)

    sql_template = find_template(index, ["sql_template.sql"])
    if sql_template is None:
        warnings.append("No sql_template.sql found. SQL stubs skipped.")
    else:
        for filename, number, name, title, purpose in SQL_STUBS:
            merged = dict(values)
            merged.update({"PHASE": title, "PHASE_NUMBER": number, "PHASE_NAME": name, "PURPOSE": purpose})
            files["sql/" + filename] = render(sql_template.read_text(encoding="utf-8"), merged)

    notebook_template = find_template(index, ["notebook_template.ipynb"])
    if notebook_template is None:
        warnings.append("No notebook_template.ipynb found. Notebook stub skipped.")
    else:
        filename, phase, purpose = NOTEBOOK_STUB
        merged = dict(values)
        merged.update({"NOTEBOOK_NAME": filename, "PHASE": phase, "NOTEBOOK_PURPOSE": purpose})
        files["notebooks/" + filename] = render_notebook(notebook_template.read_text(encoding="utf-8"), merged, source,
                                                         engine or "none")

    for name in PROJECT_TOOLS:
        source = PLAYBOOK_ROOT / "tools" / name
        if source.is_file():
            files["tools/" + name] = source.read_text(encoding="utf-8")
        else:
            warnings.append("tools/" + name + " not found in the playbook repository. Skipped.")

    for output, text in files.items():
        if output.startswith("tools/"):
            continue  # tool code is copied as it is, and may contain {{ }} on purpose
        leftover = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", text)))
        if leftover:
            warnings.append(output + " still contains unfilled placeholders: " + ", ".join(leftover))
    return files


def write_project(project_dir, files, dry_run):
    print("\nFolders")
    for folder in FOLDERS:
        print("  " + folder + "/")
        if not dry_run:
            (project_dir / folder).mkdir(parents=True, exist_ok=True)

    print("\nFiles")
    for output in sorted(files):
        print("  " + output)
        if not dry_run:
            path = project_dir / output
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(files[output], encoding="utf-8")

    # Git ignores empty folders, so empty ones get a .gitkeep file. The data/ folders are
    # left out: .gitignore ignores their contents, and the notebooks create them when needed.
    if not dry_run:
        for folder in FOLDERS:
            path = project_dir / folder
            if not folder.startswith("data/") and not any(path.iterdir()):
                (path / ".gitkeep").write_text("", encoding="utf-8")


def setup_git(project_dir, slug, title, args, warnings):
    dry_run = args.dry_run
    print("\nGit")
    if shutil.which("git") is None:
        warnings.append("Git is not installed. Skipped version control.")
        return
    run(["git", "init"], project_dir, dry_run)
    run(["git", "symbolic-ref", "HEAD", "refs/heads/main"], project_dir, dry_run)
    # Hooks are installed before the first commit, so even that commit is checked.
    if shutil.which("pre-commit") is None:
        warnings.append("pre-commit is not installed, so the hooks are not active yet. "
                        "From the project folder: pip install pre-commit && pre-commit install")
    elif not run(["pre-commit", "install"], project_dir, dry_run):
        warnings.append("`pre-commit install` failed (reason above). Run it again from the project folder.")
    run(["git", "add", "-A"], project_dir, dry_run)
    if not run(["git", "commit", "-m", COMMIT_MESSAGE], project_dir, dry_run):
        warnings.append("The first commit failed. Check `git config user.name` and `user.email`.")
        return
    # From here on, a commit made directly on main is refused (the first one has to be there).
    if dry_run:
        print("  would install the hook that refuses commits on main (protect_main.py)")
    else:
        ok, what = protect_main.install(project_dir)
        print("  main: " + what)
        if not ok:
            warnings.append("Commits on main are not blocked: " + what + ".")

    print("\nGitHub")
    if args.no_github:
        print("  Skipped (--no-github)")
    elif shutil.which("gh") is None:
        warnings.append("GitHub CLI (`gh`) not found, so no repository was created. "
                        "Install it (brew install gh), run `gh auth login`, then from the project folder: "
                        "gh repo create " + slug + " --" + args.visibility + " --source . --remote origin --push")
    else:
        ok = run(["gh", "auth", "status"], project_dir, dry_run)
        if ok:
            description = title + " - built with the Data Analysis Playbook v" + PLAYBOOK_VERSION
            ok = run(["gh", "repo", "create", slug, "--" + args.visibility, "--source", ".",
                      "--remote", "origin", "--push", "--description", description],
                     project_dir, dry_run)
        if not ok:
            warnings.append("GitHub step failed (reason shown above). The project and first commit exist locally. "
                            "After fixing it (usually `gh auth login`), run from the project folder: "
                            "gh repo create " + slug + " --" + args.visibility + " --source . --remote origin --push")

    print("\nBranch")
    run(["git", "checkout", "-b", FIRST_BRANCH], project_dir, dry_run)


def start_learning_notes(notes_dir, values, dry_run, warnings):
    """Create <slug>.md in the private notes folder from its _template.md. Returns the path, or None."""
    template = notes_dir / "_template.md"
    if not template.is_file():
        warnings.append("No private learning-notes template at " + str(template) + ". Clone "
                        "analyst-knowledge-base to ~/analyst-knowledge-base, or pass --notes-dir.")
        return None
    target = notes_dir / (values["PROJECT_SLUG"] + ".md")
    print("\nLearning notes (private, outside the project)")
    if target.exists():
        print("  exists: " + str(target))
        return target
    print("  " + str(target))
    if not dry_run:
        target.write_text(render(template.read_text(encoding="utf-8"), values), encoding="utf-8")
    return target


def main():
    args = parse_args()
    modules = read_modules()
    if args.list_modules:
        for module_slug, module in modules.items():
            counts = ", ".join("Phase " + str(n) + ": " + str(len(i)) for n, i in sorted(module["phases"].items()))
            print("  --module " + module_slug + "  (" + module["name"] + "; " + counts + ")")
        return
    unknown = [m for m in args.module if m not in modules]
    if unknown:
        sys.exit("Unknown module: " + ", ".join(unknown) + ". Available: " + ", ".join(modules))
    templates_dir = Path(args.templates).expanduser()
    if not templates_dir.is_dir():
        sys.exit("Templates folder not found: " + str(templates_dir) + "\nUse --templates to point to it.")
    index = index_templates(templates_dir)

    details = collect_details(args)
    values = build_values(details)
    slug = values["PROJECT_SLUG"]
    parent_dir = Path(args.parent_dir).expanduser().resolve()
    project_dir = parent_dir / slug

    if project_dir.exists() and any(project_dir.iterdir()):
        sys.exit("Folder already exists and is not empty: " + str(project_dir))

    # A project inside another repository would be committed to that repository too.
    enclosing = inside_git_repo(parent_dir)
    if enclosing is not None:
        sys.exit("The parent folder is inside an existing Git repository: " + str(enclosing)
                 + "\nChoose a parent folder outside it with --parent-dir.")

    # Check the dataset before anything is created, so a bad checksum leaves nothing half-built.
    data_dir, data_entries = None, []
    if args.data and args.source != "files":
        sys.exit("--data is for downloaded files; leave it out with --source " + args.source + ".")
    if args.sql_engine and args.source != "files":
        sys.exit("--sql-engine is for downloaded files; --source " + args.source + " brings its own engine.")
    if args.data:
        data_dir = Path(args.data).expanduser().resolve()
        if not data_dir.is_dir():
            sys.exit("Dataset folder not found: " + str(data_dir))
        data_entries = check_dataset(data_dir)

    warnings = []
    print(("\n" if args.data else "") + ("DRY RUN - nothing will be created\n" if args.dry_run else "") + "Project folder: " + str(project_dir))
    print("Templates: " + str(templates_dir))

    print("Data source: " + args.source + (", SQL engine: " + args.sql_engine if args.sql_engine else ""))
    files = build_files(index, values, args.extra_packages, warnings, args.source, args.sql_engine)
    # module_slug, not slug: slug is the project's name and is used below for the GitHub repository.
    for module_slug in args.module:
        add_module(files, modules[module_slug], warnings)
        print("Module: " + modules[module_slug]["name"] + " (items added to the phase Exit Checklists)")
    write_project(project_dir, files, args.dry_run)
    if data_dir is not None:
        link_dataset(project_dir, data_dir, data_entries, args.dry_run)
    setup_git(project_dir, slug, values["PROJECT_TITLE"], args, warnings)
    notes = start_learning_notes(Path(args.notes_dir).expanduser(), values, args.dry_run, warnings)

    print("\nSummary")
    print("  " + str(len(files)) + " files, " + str(len(FOLDERS)) + " folders")
    if warnings:
        print("\nWarnings")
        for w in warnings:
            print("  - " + w)
    print("\nNext steps")
    print("  1. cd " + str(project_dir))
    print("  2. python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt")
    print("  3. cp .env.example .env, then add the settings the project needs")
    if args.source == "bigquery":
        print("  3b. gcloud auth application-default login (once per computer), then fill GCP_PROJECT_ID and"
              " BQ_SOURCE_DATASET in .env, and data/raw/SOURCE.txt")
    if args.sql_engine == "duckdb":
        print("  3b. Connection test, with .venv active: python3 -c \"import duckdb; print(duckdb.__version__, "
              "duckdb.connect().execute('SELECT 1').fetchall())\"")
    if data_dir is not None:
        print("  4. Complete PROJECT_INFO.md (Available Data from data/raw/SOURCE.txt) and docs/phase_00_setup.md")
    else:
        print("  4. Complete PROJECT_INFO.md and docs/phase_00_setup.md")
    if notes is not None:
        print("  4b. Learning notes (private): " + str(notes) + " - commit them in analyst-knowledge-base, not here")
    print("  5. When the Phase 0 exit checklist is done: push the " + FIRST_BRANCH
          + " branch and open a pull request into main")


if __name__ == "__main__":
    main()
