# Playbook Quick Start

How to use the playbook day to day: setting up, starting a project, and which check to run, when, and from which folder. The full standard is in [`playbook/DATA_ANALYSIS_PLAYBOOK.md`](../playbook/DATA_ANALYSIS_PLAYBOOK.md); this page only tells you what to type.

A Word copy of this page is in [`Playbook_Quick_Start.docx`](Playbook_Quick_Start.docx).

---

## 1. Where things live

| Folder | What it holds | Git |
|---|---|---|
| `~/analytics-playbook` | The playbook, templates and tools. New projects are created from here | Public repository |
| `~/projects/<project-name>` | Each project made by `new_project.py` | One repository per project |
| `~/datasets/<source>` | Downloaded raw data, with `SOURCE.txt` and `SHA256SUMS.txt` (data in BigQuery stays there) | Never committed |
| `~/analyst-knowledge-base/08-learning-notes` | Private learning notes and interview prep, one file per project | Private repository |

Two folders, two kinds of command:

- **Starting a project:** run from `~/analytics-playbook`.
- **Everything during a project:** run from the project folder, `~/projects/<project-name>`. Every project carries its own copy of the check tools in `tools/`.

---

## 2. One-time setup (once per computer)

1. Clone the two repositories into your home folder:
   ```bash
   cd ~
   git clone https://github.com/HarjiiBoss/analytics-playbook.git
   git clone https://github.com/HarjiiBoss/analyst-knowledge-base.git
   ```
2. Log the GitHub CLI in, so `new_project.py` can create repositories:
   ```bash
   gh auth login
   ```
3. Install the check tools' requirements:
   ```bash
   pip install pre-commit nbclient nbformat ipykernel pypdf
   ```
4. Let zsh accept `#` comments in pasted commands. Without this, a pasted line with a comment fails with "unknown file attribute":
   ```bash
   echo 'setopt interactivecomments' >> ~/.zshrc && source ~/.zshrc
   ```
5. Keep raw data in `~/datasets/<source>/`, with a `SOURCE.txt` note and a `SHA256SUMS.txt` written at download (Playbook Phase 1 → Dataset Library).

---

## 3. Start a new project

Before you run anything, write a few lines of scope:

1. The question and the decision it supports.
2. What the project must cover: the methods from the matching track in `analyst-knowledge-base` (for example `06-crm-analytics/00-README.md`), and the Project-Type Module in the playbook if one exists.
3. What is out of scope and why, including anything the data cannot support.

The scope fixes which analyses are done; the findings still come from the data. Keep it short: it guides the set-up, it is not Phase 0. Create the project straight after (steps below), then write every Phase 0 decision (definitions, analysis rules, blinding statement) directly into `PROJECT_INFO.md` and the assumption register as it is made, and commit as you go. The dated commits show the rules were written before any outcome data was seen.

Then, from `~/analytics-playbook`:

1. Get the latest templates:
   ```bash
   cd ~/analytics-playbook && git checkout main && git pull
   ```
2. See what would be created, without creating anything:
   ```bash
   python3 tools/new_project.py --dry-run --title "Project Title" --domain "Credit Risk" --data ~/datasets/<source>
   ```
3. Create it. Drop `--data` if the data is not in the Dataset Library yet. Repositories are private until you make them public at the end of Phase 5:
   ```bash
   python3 tools/new_project.py --title "Project Title" --industry "Industry" --domain "Credit Risk" --data ~/datasets/<source>
   ```
   Add `--module <name>` when a Project-Type Module fits the project (`--module credit-risk`, say): its items become boxes in each phase's Exit Checklist. `python3 tools/new_project.py --list-modules` lists the names.
   If the data stays in BigQuery instead of being downloaded, use `--source bigquery` in place of `--data`. It adds the BigQuery packages, the BigQuery settings in `.env.example`, a `data/raw/SOURCE.txt` to fill in, and a loading notebook that checks the tables against a snapshot instead of a checksum.
   If you will query downloaded files with DuckDB, add `--sql-engine duckdb`. It adds the package, and to the loading notebook the code that runs `sql/01_data_preparation.sql` one step at a time (`run_step(1)`) and checks dates inside the database. For another engine, add its package yourself, for example `--extra-packages mysql-connector-python`.
4. Go into the project and set up its Python environment:
   ```bash
   cd ~/projects/<project-name>
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
   For a BigQuery project, also log in once per computer with `gcloud auth application-default login`, and fill in `GCP_PROJECT_ID` and `BQ_SOURCE_DATASET` in `.env`.
5. Confirm the setup is right:
   ```bash
   python3 tools/check_phase.py 0
   ```
   The first three lines should say PASS. The unticked boxes it lists are your Phase 0 to-do list.
   Then test the database connection, with `.venv` active, and record the date, the engine's version and the result under Environment Setup in `docs/phase_00_setup.md`. A project with no database skips this.
   DuckDB:
   ```bash
   python3 -c "import duckdb; print(duckdb.__version__, duckdb.connect().execute('SELECT 1').fetchall())"
   ```
   BigQuery (reads `GCP_PROJECT_ID` from `.env`):
   ```bash
   python3 -c "import os; from dotenv import load_dotenv; from google.cloud import bigquery; load_dotenv(); print(list(bigquery.Client(project=os.environ['GCP_PROJECT_ID']).query('SELECT 1').result()))"
   ```
   MySQL or PostgreSQL (reads `DATABASE_URL` from `.env`, for example `mysql+mysqlconnector://user:password@localhost/database`):
   ```bash
   python3 -c "import os, sqlalchemy as sa; from dotenv import load_dotenv; load_dotenv(); print(sa.create_engine(os.environ['DATABASE_URL']).connect().execute(sa.text('SELECT VERSION()')).fetchall())"
   ```
   In DuckDB 2.0, `con.sql(...).fetchone()` no longer works; use `.fetchall()` or `.df()`.
6. You are now on the `phase-0-scoping` branch. Fill in `PROJECT_INFO.md` and `docs/phase_00_setup.md`.
7. Your private learning notes file is at `~/analyst-knowledge-base/08-learning-notes/<project-name>.md`. Commit it in that repository, never in the project.

---

## 4. Work through a phase

The same loop for every phase, 0 to 5. Run everything from the project folder.

1. **Branch.** Start each phase on its own branch (Phase 0's is made for you):
   ```bash
   git checkout main && git pull
   git checkout -b phase-2-business-analysis
   ```
2. **Work.** Write notebooks and SQL. Fill in `docs/phase_0N_*.md` as you go, including Methods Explained.
   For an analysis notebook (Phase 2 onwards), start from the template: `cp ~/analytics-playbook/templates/notebooks/analysis_template.ipynb notebooks/03_business_analysis.ipynb`. Save each result with `save_table(df, "p2_name.csv")` and adapt the Plausibility Checks at the end.
   Open Jupyter from the project's environment every time: `source .venv/bin/activate`, then `jupyter lab`. Started without it, Jupyter uses another Python (such as Anaconda's) that lacks the project's packages, and the first import fails.
   With DuckDB, profile each raw table before cleaning it. The loading notebook has the cell; from the terminal it is `python3 tools/profile_data.py data/raw/orders.csv`. Read both saved tables before committing them, and list columns with personal data in `private`.
   Before editing a notebook anywhere outside Jupyter (VS Code, an AI assistant), close its tab in Jupyter, and reopen it from the file browser afterwards. An open tab saves over the file, and Reload from disk then loads the overwritten version.
3. **Commit in small steps, staging files by name:**
   ```bash
   git add notebooks/02_business_analysis.ipynb docs/phase_02_business_analysis.md
   git commit -m "feat: churn rate by tenure band"
   ```
   Avoid `git add -A` and `git add .`. They also stage scratch notebooks, `.DS_Store` and data files that happen to be in the folder. The pre-commit hooks run on every commit. If a hook fails, the commit did not happen: fix what it names and commit again. Another hook refuses a commit made directly on `main`.
4. **End of phase.** In each notebook you changed: restart the kernel, run all cells, save. Then:
   ```bash
   python3 tools/check_phase.py 2
   ```
5. **Fix and tick.** Fix every FAIL using the "To fix" lines it prints. Tick each Exit Checklist box in the phase document; for a box that does not apply, tick it and add the reason, for example "(not applicable: no experiment)". Run the check again until every line says PASS.
6. **Push and review:**
   ```bash
   git push -u origin phase-2-business-analysis
   ```
   Open the pull request on GitHub. The template lists the checks. GitHub then runs the checks that need no raw data, and shows a green tick or a red cross on the pull request. Wait for the tick before merging; for a cross, click Details to see which check failed, fix it, commit and push again. Squash-merge it, then delete the branch.
7. **Back to main** before the next phase, once the branch is deleted on GitHub:
   ```bash
   python3 tools/sync_main.py
   ```
   It updates `main` and deletes the local branches whose changes are in it. If it stops or keeps a branch, it says why. In a repository without a `tools/` folder, run `python3 ~/analytics-playbook/tools/sync_main.py`.

---

## 5. Which check runs when

| When | Command (from the project folder) | Runs by itself? | What it catches |
|---|---|---|---|
| Every commit | The pre-commit hooks | Yes, on `git commit` | Large files, private keys, API tokens and passwords, merge markers; notebook problems when a notebook changes; figures not in the outputs when README or `docs/` changes |
| Every commit | The hook on `main` | Yes, on `git commit` | A commit made directly on `main`, for example after a skipped `git switch -c`. Nothing is committed and the changes stay in place |
| Every push | The pre-push hook | Yes, on `git push` | Local `main` behind GitHub. A warning only; the push goes ahead |
| Every push, on GitHub | GitHub Actions (`.github/workflows/checks.yml`) | Yes, after `git push` | The commit hooks again on every file, and figures in the phase documents; once the repository is public, also the Tableau workbook and publication checks |
| End of Phase 0 | `python3 tools/check_phase.py 0` | No | Wrong branch, hooks not installed, any hook failing on any file |
| End of Phases 1–4 | `python3 tools/check_phase.py N` | No | All of the above, plus a notebook that fails when run top to bottom from a fresh kernel, figures in the phase documents that no output holds, and the chart check |
| End of Phase 5 | `python3 tools/check_phase.py 5` | No | All of the above, plus figures in the write-up that no output holds, the Tableau workbook against the dashboard standards, and template text, author notes, open boxes, stale index dates, local paths, private notes and references, unpinned packages or unused scaffolding left in the repository |
| Any time, one notebook | `python3 tools/check_notebooks.py notebooks/<file>.ipynb` | No | Empty cells, cells run out of order, saved errors, local paths, outputs that change on every run |
| Any time, the write-up | `python3 tools/check_figures.py .` | No | Figures in README, project page and executive summary not found in the outputs, or that may have been rounded twice; causal and predictive wording listed for review |
| Any time, the charts | `python3 tools/check_charts.py` | No | Kept charts missing from `docs/charts.md`, chart types that do not match their relationship, 3D charts, bar charts that do not start at zero |
| Any time, the dashboard | `python3 tools/check_twbx.py` | No | Sheet names out of order, FIXED fields used as SUM, tooltips on KPI and text sheets, typed figures, millions formats with no decimal, dual-axis tooltips |
| After a page, post or figure outside the projects changes | `python3 tools/check_published.py surfaces`, or `posts ~/analyst-knowledge-base/09-content` (both from `~/analytics-playbook`) | No | Figures on the site card, profile README, carousels and calendar posts that the project does not hold, or that `docs/published_surfaces.md` misses; a playbook card behind the current version |
| Before a deck's PDF is merged | `python3 tools/check_deck.py <deck>.pptx <slides>.pdf` (from `~/analytics-playbook`) | No | Words missing from the PDF, such as a cut-off chart label; a different number of pages; speaker notes in the PDF; slides without notes or sources; pasted charts; notes too long for the time |

`check_phase.py` changes nothing; it only reports. Add `--no-execute` when a notebook queries BigQuery or another paid service, and run those notebooks yourself from a restarted kernel instead. `python3 tools/check_phase.py --list` shows what each phase runs.

---

## 6. When a check fails

| Message | What it means | Fix |
|---|---|---|
| `You are on main` | Phase work is on `main` | `git checkout -b phase-N-description`, then commit there |
| `pre-commit is installed, but not in this clone` | Hooks not set up in this project | `pre-commit install` |
| `cells run out of order` | Saved outputs did not come from one top-to-bottom run | Restart the kernel, run all cells, save |
| `fails when run from a fresh kernel` | The notebook depends on something run earlier or elsewhere | Fix the cell named, then restart and run all |
| `absolute local path: /Users/...` | A path to your Mac is in the code or its output | Use a path relative to the project (`data/raw/...`), re-run the cell, save |
| A figure listed by `check_figures.py` | That number is in the text but not in any output | Correct the text from the output; if derived and checked by hand, add it to `.figures-allow` with its calculation |
| `May be rounded twice` | The figure matches only a value that was already rounded and ends in 5, such as 0.606 against 0.6055 | Round it again from the saved table, which holds more decimals; if the value is exact, add the figure to `.figures-allow` |
| `Wording to review against Principle 4` | A sentence claims a cause or a prediction | Keep it only if the evidence reaches that level (an experiment; held-out data); otherwise rewrite it as an association. It is a warning and does not fail the check |
| `Not in docs/charts.md` | A kept chart has no row in the chart register | Add a row: file, relationship, chart type, title (Playbook → Chart Selection) |
| `bar chart axis starts at` | A bar chart's value axis does not start at zero | Set the lower limit to 0, re-run the cell, save |
| `template comment` or `placeholder` | Template text left in a document | Delete it or fill it in |
| `SQL template text` | A `.sql` stub from `new_project.py` left as it was made | Delete the file if the phase used no SQL; otherwise replace the template lines |
| `.gitkeep` | A placeholder file in a folder that now has files, or was never used | `git rm` it; for an unused folder, also remove its line from the README folder tree |
| `no figures listed` | `.figures-allow` holds only its template comments | `git rm .figures-allow` |
| `template placeholder value` | `.env.example` still has an example value such as `dataset_name` | Write the value the project uses (only for settings that are not secret) |
| `author note or placeholder` | A note for the author or a template placeholder left in a notebook cell | Delete the line or fill it in, then restart and run all |
| `template instruction` | A template sentence such as "Document how missing values were handled." left in a document | Replace it with what was done, or delete it |
| `playbook reference` | `.gitignore`, `.pre-commit-config.yaml`, `.figures-allow` or `requirements.txt` cites the playbook | Delete the reference |
| `no settings listed` | `.env.example` holds only its template comments; the project reads no settings | `git rm .env.example`; remove its README step and the `load_dotenv` lines |
| `not pinned to an exact version` | `requirements.txt` lists packages without versions | `pip freeze`, then keep the packages the project imports, as `name==version` |
| `output changes on every run` | A cell prints an object's memory address, so the notebook changes on each re-run | End the line with `;` or assign the result (`_ = ...`), re-run, save |
| `used as SUM; use MIN` | A FIXED field is summed on a sheet | Right-click the pill → Measure → Minimum; save the workbook |
| `tooltips are on` | A KPI or text sheet shows a tooltip | Worksheet → Tooltip → untick Show tooltips |
| `typed figure` | A number is typed into dashboard text, a title or a label | Insert it from a field instead |
| `millions with no decimal` | A number format in millions shows no decimal place | Format → Numbers → Currency (Custom), 1 decimal |
| `dual-axis tooltip shows the axis field` | The tooltip repeats the axis field and its format | Show the value from a separate calculated field with its own default format |
| `not NN - Type - Name` or `numbered after` | A sheet name breaks the numbering | Rename: KPIs, then charts, then tables, then text sheets |
| `detect secrets` hook fails | A token or password-like value is in a staged file | Remove it, keep it in `.env` instead, and replace the token at its provider if it was real. If it is not a secret, end the line with `# pragma: allowlist secret` |
| `unticked box` | A box is still open in a published document (an Exit Checklist, the blueprint's Validation Checklist, a review checklist) | Tick it when done; for one that does not apply, tick it and add the reason, for example "(not applicable: no experiment)" |
| `documentation_index.md: ... Last Updated` or `is 'In Progress'` | The index's date is older than the file's last change, or a document is not marked Complete | Update the date and status; remove the row for a document the project does not use |
| `private reference` | A published file names the private knowledge base or one of its files | Delete the reference; state the point in the document itself, or cite a public source |
| `Stopped: you are on main` | The branch step was skipped | `git switch -c <branch-name>`, then the same `git commit` again |
| `local main is N commit(s) behind GitHub` | A pull request was merged and this clone has not caught up | `python3 tools/sync_main.py` before the next branch |
| `refusing to allow an OAuth App to create or update workflow` | The GitHub login on this computer may not push workflow files | `gh auth refresh -h github.com -s workflow`, then push again |
| `is in no public document of` | A post or carousel quotes a figure its project does not state | Correct the post from the project. If the figure is right (a sum, or a value only in an output file), add it to `.figures-allow` in the content folder with its calculation |
| `not in the PDF` | A label or line of the deck was cut off in the export, or the PDF is older than the deck | Widen the box or chart in PowerPoint, export the PDF again, run `check_deck.py` again |
| `large files` hook fails | A file over 5 MB was staged, usually data | `git restore --staged <file>`; add its folder to `.gitignore` if needed |

---

## 7. Finishing a project (Phase 5)

1. Write the executive summary first, then the README, project page and dashboard text from it.
   - README finding charts: `cp ~/analytics-playbook/templates/notebooks/report_charts_template.ipynb notebooks/05_report_charts.ipynb`, then replace the examples.
   - Dashboard: write the build guide from `~/analytics-playbook/templates/docs/tableau_build_guide_template.md` (a Word document kept outside the repository), follow `docs/house_style.md` (1366 × 768), and export the preview to `assets/dashboard_preview.png`. After publishing, check the dashboard on Tableau Public as well as in Desktop.
   - Slides, for a project you will feature or discuss in interviews: agree the audience, the decision and the slide titles in `docs/presentation_notes.md` first, then build the deck. Keep the PowerPoint file private and add only the PDF to `docs/`, once `check_deck.py` finds nothing to fix.
2. Run `python3 tools/check_phase.py 5` until every line says PASS.
3. Merge the Phase 5 pull request.
4. Make the repository public on GitHub (Settings → General → Danger Zone → Change visibility).
5. On the repository's main page, fill in the About box (the gear icon): description, project page link and topics.
6. In its own pull request, fill in `docs/published_surfaces.md` (every place the findings appear, the figures each quotes, the date checked) and tick the After the Merge boxes in `docs/phase_05_reporting.md`. Then, from `~/analytics-playbook`, run `python3 tools/check_published.py surfaces`. It compares your list with the portfolio site card and the profile README.

---

## 8. Projects made before v3.6.3

Projects created before this version do not have `tools/check_phase.py`, and the older ones have no `tools/` folder at all. To add the current tools to a project, on a branch:

```bash
cd ~/projects/<project-name>
git checkout -b chore-update-check-tools
mkdir -p tools
cp ~/analytics-playbook/tools/check_figures.py ~/analytics-playbook/tools/check_notebooks.py \
   ~/analytics-playbook/tools/check_publication.py ~/analytics-playbook/tools/check_phase.py \
   ~/analytics-playbook/tools/check_charts.py ~/analytics-playbook/tools/check_twbx.py \
   ~/analytics-playbook/tools/sync_main.py tools/
git add tools/ && git commit -m "chore: update check tools to the current playbook"
```

The pre-commit hooks also need `.pre-commit-config.yaml`; copy it from `~/analytics-playbook/templates/pre-commit-config.yaml` to `.pre-commit-config.yaml` and run `pre-commit install`, which sets up the commit and push hooks. For the checks on GitHub, copy `~/analytics-playbook/templates/github-checks.yml` to `.github/workflows/checks.yml`.

The hook that refuses commits on `main` lives in the `.git` folder, which is never pushed. Add it once to every older project and every new clone, the portfolio site and profile README included; `--list` only shows which repositories it would reach:

```bash
python3 ~/analytics-playbook/tools/protect_main.py --all --list
python3 ~/analytics-playbook/tools/protect_main.py --all
```

Projects made before v3.6.8 also need the chart register: copy `~/analytics-playbook/templates/docs/charts_template.md` to `docs/charts.md` and add a row for each kept chart.

Projects made before v3.7.0 that still have a dashboard to build: copy `~/analytics-playbook/templates/docs/house_style_template.md` to `docs/house_style.md`.

---

## 9. A take-home test

For an employer's timed test, skip `new_project.py`. The rules and the time split are in the playbook, Part II → Short Route.

1. Make a private folder and copy the answer template into it:
   ```bash
   mkdir -p ~/take-homes/<company>
   cp ~/analytics-playbook/templates/take_home_template.md ~/take-homes/<company>/README.md
   ```
2. Do the work in one notebook or SQL file, and write the answer in `README.md`.
3. Before sending, run both checks from `~/analytics-playbook`:
   ```bash
   python3 tools/check_notebooks.py --execute ~/take-homes/<company>/<file>.ipynb
   python3 tools/check_figures.py ~/take-homes/<company> --text README.md
   ```
4. Never put the brief, the data or your answer in a public repository.
