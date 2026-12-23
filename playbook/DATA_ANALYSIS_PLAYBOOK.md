# Data Analysis Playbook
## A Personal Standard Operating Procedure for End-to-End Analytics Projects

**Author:** Taofeek Salami  
**Current Version:** 3.25.0  
**First Formalized:** July 2026 (Project 08 — Fintech Credit Risk Analysis)  
**Last Updated:** December 2026

---

# Purpose

This playbook defines my standard operating procedure for approaching analytics projects from initial business problem to final business recommendation.

It is designed to ensure that every project follows a consistent, reproducible, and evidence-based workflow regardless of the industry, dataset, or analytical tools involved.

Rather than documenting a single project, this document captures the principles, standards, workflows, and quality controls that govern how I perform analytical work.

It serves four primary purposes:

- Standardize analytical workflows.
- Improve reproducibility and documentation.
- Produce technically defensible analyses.
- Deliver business insights that stakeholders can confidently act upon.

This playbook is intentionally tool-agnostic. Whether using SQL, Python, Excel, Tableau, R, DuckDB, Spark, or another platform, the underlying analytical process remains the same.

---

# Philosophy

Technology changes quickly.

Analytical thinking does not.

SQL syntax evolves.

Visualization tools improve.

Programming languages gain new libraries.

Business problems, however, continue to require the same fundamental process:

- Understand the problem.
- Evaluate the available evidence.
- Select an appropriate analytical method.
- Validate the results.
- Communicate findings honestly.
- Support business decisions.

This playbook exists because professional analytics is not defined by knowing the most sophisticated algorithm.

Professional analytics is defined by consistently applying sound analytical reasoning, transparent methodology, and disciplined documentation.

---

# Guiding Principle

> **The objective is not to produce impressive analysis.**
>
> **The objective is to produce trustworthy analysis.**

Every decision made throughout a project should improve one or more of the following:

- Accuracy
- Transparency
- Reproducibility
- Interpretability
- Business usefulness

If a technique increases complexity without improving these qualities, it should be reconsidered.

---

# Version History

| Version | Date | Major Changes |
|----------|------|---------------|
| 1.0 | July 2026 | Initial five-phase workflow, documentation standards, technical standards |
| 2.0 | July 2026 | Added Analytical Language & Evidence Standards |
| 2.1 | July 2026 | Added Report Structure & Prose Standards |
| 2.2 | July 2026 | Added Oral Presentation Planning |
| 2.3 | July 2026 | Added Presentation Building & Delivery Standards |
| 3.0 | August 2026 | Major restructuring. Added Method Selection Framework, Model Validation Standards, Business Metric Design Framework, Cross-Track Thinking, Model Documentation Standards, Analytical Reference Map, improved workflow architecture, and reduced redundancy throughout the playbook. |
| 3.1 | August 2026 | Added Branching Strategy to Version Control Standards |
| 3.2 | October 2026 | Added decision rules fixed before data access (Phase 0), data provenance, raw and clean layers and raw-to-clean reconciliation (Phase 1), Single Source of Truth (Documentation Standards), the Not testable status (Assumption Register), and the Notebook Header and Code Comment Standards. Phases renumbered 0 to 5 (Analytical Method Selection, formerly Phase 2.5, is now Phase 3). Templates simplified to match, and the project scaffolding tool moved into the playbook repository. |
| 3.3 | October 2026 | Added date-range reconciliation and explicit date locale (Phase 1), Plausibility Checks (Principle 7), Figures in Text (Single Source of Truth), figure and metric-definition checks (Final Quality Review, Quality Assurance), and Principle 9 on AI-assisted work. Based on a full audit of the portfolio. |
| 3.4 | October 2026 | Templates and the scaffolding tool brought level with the playbook. Added Published Surfaces and Corrections and Withdrawals, Predictive Claims, Reporting Statistical Results, Chart Integrity, external-figure sourcing, unit of analysis and denominator in metric definitions, reproducibility details (seeds, pinned versions, restarted kernel, no local paths), client work under Security, the Phase 5 order of work (executive summary first), a Figures Quoted notebook cell and a pull request template. Fixed the aggregates check for distinct counts and the accuracy example in Principle 8. Removed duplicated sections so each standard is stated once. |
| 3.5 | October 2026 | Added the Dataset Library (Phase 1): raw data kept outside the repositories in `~/datasets/`, one folder per source with its source note and checksums recorded at download, and linked into a project by `new_project.py --data`. The notebook template checks the checksums before loading. |
| 3.6 | October 2026 | Added Automated Checks (Part V): pre-commit hooks set up by `new_project.py` (large files, private keys, merge markers, notebook checks, figures in text) and `tools/check_notebooks.py`, including a fresh-kernel run at the end of each phase. Added Project-Type Modules for experiments (from Project 9) and credit risk (from Project 8). |
| 3.6.1 | October 2026 | Added Reasoning in the Project Files (Documentation Standards): a Methods Explained section in every phase document and `docs/learning_notes.md`, created by `new_project.py`. Added Analysis Rules for Observational Projects (Phase 0) with a Reason for every rule, from Project 10. |
| 3.6.2 | October 2026 | Added Public and Private Content (Repository Standards): learning notes move to the private financial-model-foundation repository, Published Surfaces moves from the README to `docs/published_surfaces.md`, and `tools/check_publication.py` checks a repository before it goes public. Methods Explained rewritten as a decision record for a reviewer. |
| 3.6.3 | October 2026 | Added `tools/check_phase.py`, one command that runs every check due at the end of a phase, and a line for it in each phase exit checklist and the pull request template. Added `guide/QUICKSTART.md` (with a Word copy): setting up, starting a project, and which check to run when and from which folder. `check_publication.py` no longer reads the check tools themselves. |
| 3.6.4 | October 2026 | Added provenance for data that stays in a warehouse (Phase 1 → Data Provenance): `new_project.py --source bigquery` adds the BigQuery packages, the BigQuery settings in `.env.example`, a `SOURCE.txt` to fill in, and a Warehouse Snapshot Check in the loading notebook in place of the checksum check. The project `.gitignore` ignores `.virtual_documents/` and `Untitled*.ipynb`. From Project 10 planning. |
| 3.6.5 | November 2026 | The private study repository was renamed `analyst-knowledge-base` (formerly `financial-model-foundation`) and reordered; learning notes are now in `08-learning-notes/`. `new_project.py`, `check_publication.py`, the README and the Quick Start (and its Word copy) use the new path. |
| 3.6.6 | November 2026 | `new_project.py` fills source-specific text into the templates: a `--source bigquery` project's SQL stubs show a fully qualified table instead of MySQL's `USE`, and its PROJECT_INFO Available Data comment names `SOURCE.txt` and `WAREHOUSE_SNAPSHOT.csv` instead of `SHA256SUMS.txt`. Power BI removed from the tool-agnostic list in the introduction. |
| 3.6.7 | November 2026 | Added Chart Selection (Part IV, before Chart Integrity): name the relationship a chart shows, then choose the chart, using the nine relationships of the Financial Times Visual Vocabulary with an example from each track. Added a chart-type check to the Phase 5 Final Quality Review and the dashboard checklist. |
| 3.6.8 | November 2026 | Added `tools/check_charts.py` and the chart register `docs/charts.md` (Chart Selection): every kept chart is registered with its relationship and chart type, and chart code is checked for 3D charts and bar charts that do not start at zero. It runs as a pre-commit hook and in `check_phase.py` from Phase 1. `new_project.py` copies the tool and creates the register. |
| 3.6.9 | December 2026 | Template fixes from Project 10. Every phase template has an AI Assistance table (Principle 9) and an exit-checklist item to update the README. `new_project.py --source bigquery` gives Phase 1 a warehouse Provenance table and checklist line. PROJECT_INFO metric blocks ask the ten questions of the Business Metric Design Framework. The Phase 3 Validation Plan records the primary comparison, how other comparisons are handled and the random seed. Phase 4 sections note how to fill them when no predictive model is built. Presentation notes are a stakeholder briefing; interview preparation stays in the private learning notes. |
| 3.7.0 | December 2026 | Added the house style (`templates/docs/house_style_template.md`, copied by `new_project.py` to `docs/house_style.md`): navy and gold palette with one gold, typography including tooltips, a 1366 × 768 canvas, KPI cards, panels, chart treatment and tooltip settings, from Projects 8 and 10. The Tableau blueprint records only departures from it. Added `templates/notebooks/report_charts_template.ipynb`: README finding charts are drawn in code from the result tables and the house style colours, saved as `outputs/chart_NN_<name>.png`. The dashboard preview goes in `assets/` and needs no chart-register row (Dashboard Build Standards). |
| 3.7.1 | December 2026 | `check_publication.py` also reports scaffolding from `new_project.py` that was never used or filled in: template text in `.sql` files, `.gitkeep` files (in folders that now hold files, or folders never used), a `.figures-allow` with no figures, and template placeholder values in `.env.example`. Project 10 passed the check with all four still in the repository. |
| 3.8.0 | December 2026 | Added the Product Analytics (event data) module from Project 10 (Project-Type Modules): unit and session key, funnel and segment definitions, ordering tolerance, placeholder values, sensitivity funnel, user-clustered standard errors, and recommending where to test rather than a gain. Each module now names its track in analyst-knowledge-base. |
| 3.9.0 | December 2026 | Phase 2–5 templates trimmed to one frame (intro, Phase Status, the phase's own sections, Methods Explained, AI Assistance, Exit Checklist, Phase Outcome), modelled on Project 9's phase documents and checked against Project 10's. Removed sections that repeated PROJECT_INFO or the Exit Checklist; kept Initial Recommendations, Lessons Learned and Future Opportunities, which carried findings in Project 10. Limitations is the heading for limits in Phases 2–4. Phase 5's review and publication items are grouped in its Exit Checklist. Phase 1 loses its duplicate deliverables checklist. Existing projects keep their documents. |
| 3.9.1 | December 2026 | `docs/published_surfaces.md` gains a Figures quoted column, so a changed figure shows which surfaces to update, and rows for the dashboard and an X post (Published Surfaces). |
| 3.9.2 | December 2026 | Quick Start (and its Word copy): starting a project begins by writing the scope (question and decision, what the project must cover from the knowledge-base track and any Project-Type Module, what is out of scope), before `new_project.py` runs. |
| 3.10.0 | December 2026 | `tools/check_figures.py` lists causal and predictive wording in the README, project page and executive summary ("causes", "drives", "led to", "because of", "predicts" and similar) for review against Principle 4, skipping sentences that negate or condition the claim. A warning only: it never changes the exit code. `--no-claims` turns it off. |
| 3.10.1 | December 2026 | Quick Start (and its Word copy): the scope written before `new_project.py` is a few lines, not Phase 0. The project is created straight after, and every Phase 0 decision is written into `PROJECT_INFO.md` and the assumption register as it is made and committed as it goes, so the commits date the rules. |
| 3.11.0 | December 2026 | Template fixes from Project 11. The notebook template gains `check_rows` (stops when a join or filter changes the row count by anything other than the logged amount) and a Date Check cell using `check_dates` (stops on unparsed dates, dates outside the documented period, or dates running against an ID that rises with time). Notebook templates lose author instructions and playbook citations, the Figures Quoted cell, the default `RANDOM_SEED` and the report-charts "After the Last Chart" cell (now under Dashboard Build Standards). `.gitignore` ignores DuckDB files, no longer keeps empty `data/` folders, and lists the warehouse snapshot only for `--source bigquery`. The SQL template's environment example is engine-neutral; `.figures-allow` has a neutral example. Every phase's Exit Checklist includes the documentation index and glossary; Phase 5's published-surfaces item moves to an After the Merge checklist. |
| 3.12.0 | December 2026 | Dashboard standards from Project 11. A Tableau build-guide template (`templates/docs/tableau_build_guide_template.md`): the layout as renamed tiled containers with fixed sizes (Project 10 as the reference), floating only for true overlays, and the Tableau recipes checked while building. Sheets are numbered KPIs, charts, tables, text. The house style sets tooltip values in Tableau Bold navy and panel figures in Tableau Bold, and says how a highlight table marks its finding (a key line, no gold). FIXED fields on a view use MIN; text sheets have tooltips off; the dashboard is checked on Tableau Public after publishing. |
| 3.13.0 | December 2026 | Check tools from Project 11. New `tools/check_twbx.py` reads the saved Tableau workbook: sheet order, FIXED fields used as SUM, tooltips on KPI and text sheets, typed figures, millions formats with no decimal and dual-axis tooltips; `check_phase.py 5` runs it. `check_publication.py` also reports author notes in notebooks and Markdown, playbook references in config files, an `.env.example` with no settings and unpinned packages; the `.pre-commit-config.yaml` and `requirements.txt` templates lose their playbook references. `check_figures.py --text` accepts a path outside the project. `check_notebooks.py` reports outputs that change on every run. |
| 3.13.1 | December 2026 | Quick Start (and its Word copy) from Project 11: open Jupyter from the project's `.venv`, and close a notebook's Jupyter tab before editing it elsewhere; `check_twbx.py` and the v3.13.0 messages in the check tables; Phase 5 fills in `docs/published_surfaces.md` after the merge and writes the build guide from its template. |
| 3.14.0 | December 2026 | Added the CRM module from Project 11 (Project-Type Modules): customer and purchase defined as a buying occasion, net revenue with cancellations paired to the purchase they reverse, RFM scored with shared ties and a segment map fixed before scoring, "inactive" rather than churned, MBG/NBD with a holdout pass mark and fallback, the Gamma-Gamma check, value-risk grid axes that are not built from each other, revenue at risk as an upper bound, clustering checked for stability and against RFM, and reruns without the largest customers. |
| 3.15.0 | December 2026 | `new_project.py --module` copies a Project-Type Module's items into each phase document's Exit Checklist, read from the playbook when the project is created (`--list-modules` lists them). A `detect-secrets` pre-commit hook stops API tokens and values assigned to names such as `password` or `api_key`, with its random-string detectors off. |
| 3.15.1 | December 2026 | Audit fixes: the README lists the projects built with the playbook (Projects 8 to 11) and the companion repository by its current name (analyst-knowledge-base), and the repository has its MIT `LICENSE`. The Directory Structure and Documentation Standards list every file `new_project.py` creates; Dashboard Build Standards, the Phase 5 Exit Checklist and the pull request template name `check_twbx.py`; the pull request template points to `check_rows`; the README template's tree and Reproducibility steps cover `tools/`, `data/raw/` and Jupyter from the `.venv`. |
| 3.16.0 | December 2026 | From the second Project 11 audit. `check_publication.py` reports boxes left unticked in published documents (a box that does not apply is ticked with its reason) and documentation-index rows not Complete or dated before the file's last change. New `tools/check_release.py`, kept in this repository, checks each release: Current Version, Last Updated, the bold Version History row, `PLAYBOOK_VERSION` and the Word Quick Start footer agree, every tool is copied and every tool and template is in the README tree and used. Phase 0 names the scope and `--module`; `.env.example` only while settings are read; Security names the secrets hook; Quality Assurance and Standard Deliverables follow the current checks. |
| 3.16.1 | December 2026 | Fix from Project 12: with `--module`, `new_project.py` (v3.15.0 to v3.16.0) reused the name `slug` for the module loop, so the GitHub repository was created under the last module's name instead of the project's. The loop variable is renamed, and `check_release.py` now runs a dry run with every module and the GitHub step included, and checks the folder, repository and next steps carry the project's name. |
| 3.17.0 | December 2026 | Dashboard and chart design from Project 8's dashboard and the Project 12 chart audit (`templates/docs/house_style_template.md`, the build-guide and blueprint templates, the report-chart notebook). Chart cards (`card` `#F5F5F5`, padding 4, no border) on a white page; marks that are not the finding are navy on a card, since light grey is 1.29 : 1 there; a `footer_band` strip; filters inside the title band; one dashboard by default, and navigation with the current page in gold when there are two; caveat notes inside the chart next to the mark. Report charts carry a source line, and interval whiskers a white outline so they show on navy and gold bars. Chart Integrity: no title claim resting on a segment under the minimum size, and own-scale panels say so. |
| 3.17.1 | December 2026 | Template fixes from Project 12. `PROJECT_INFO.md` records the playbook version; the Phase 0 template loses its Concept Notes section (terms belong in the glossary, reasoning in Methods Explained); every Exit Checklist covers the README's Status line and the Status and Last Updated rows in `PROJECT_INFO.md`; `requirements.txt` lists `pypdf` for `check_figures.py`; `.gitignore` ignores Tableau recovery files (`*.twbr`); interval whiskers have the white outline on their caps as well as their lines. `new_project.py --module` no longer copies references to the private analyst-knowledge-base into projects. The GitHub About box is part of the Phase 5 publishing steps (Order of Work, After the Merge, Quick Start and its Word copy). The README lists Project 12. |
| 3.18.0 | December 2026 | Check tools and Git tools from Project 12. `check_phase.py` (Phases 1–5) also checks the figures in the phase documents written so far, and fails on one no output holds: three rounding errors in Project 12 were merged because only the README, project page and executive summary were read. `check_figures.py` skips canvas sizes (1366 × 768); `check_publication.py` reports references to the private analyst-knowledge-base; `check_charts.py` skips `data/`; `check_twbx.py` accepts the level of an interval ("95% interval"). New `tools/sync_main.py`: after a merge it updates `main` and deletes the finished local branches, squash merges included (Branching Strategy); as a pre-push hook it warns when local `main` is behind GitHub. |
| 3.19.0 | December 2026 | SQL and the loading notebook from Projects 11 and 12. New `new_project.py --sql-engine duckdb`: adds the package, and to the loading notebook a cell that runs a SQL file step by step (`run_step(n)` prints each step's title) and `check_dates_sql`, the same three date rules as `check_dates` run inside the database. The SQL template is divided by `-- @step N: title` lines for every engine, and its empty Assumptions, Limitations and Related Documentation blocks are gone (new section SQL in Steps). The Quick Start (and its Word copy) has a connection test for each engine, and the Phase 0 checklist asks for its version, date and result. |
| 3.20.0 | December 2026 | Output standards from Project 12. File Naming Standards state the conventions in use: SQL numbered by phase, notebooks in run order, result tables `pN_<name>.csv`, kept charts `chart_NN_<name>.png`. A value is rounded once, where it is printed or written: `save_table` in the notebook templates saves result tables unrounded, to 12 significant digits, and checks their names. `check_figures.py` fails on a figure that matches only a value already rounded to end in 5 (0.606 against 0.6055), which found two wrong last digits in Project 12. New `templates/notebooks/analysis_template.ipynb`, copied at the start of Phase 2, ends with a Plausibility Checks section that re-reads the saved tables and stops if a check fails (Principle 7). Every notebook template cell has an id, checked by `check_release.py`. |
| 3.21.0 | December 2026 | Automation. GitHub Actions: every new project gets `.github/workflows/checks.yml` (from `templates/github-checks.yml`), which runs the commit hooks and the figures in the phase documents after each push and, once the repository is public, the Tableau workbook and publication checks; the playbook's own workflow runs `check_release.py`, then builds a project with every module and runs its checks. New `tools/profile_data.py`, called from the DuckDB loading notebook, saves a profile of each column and its most common values, with counts only for text and identifier columns that could hold personal data. It reproduced Project 12's hand-written profile: blanks, codes, ranges and category counts. |
| 3.22.0 | December 2026 | Published figures. New `tools/check_published.py`, which stays in the playbook: `posts` checks every figure on a carousel or calendar post against the named project's public documents; `surfaces` compares each project's `docs/published_surfaces.md` with the portfolio site card and the GitHub profile README, and the site's playbook card with this version. Updating that card is now part of a release (Continuous Improvement). `sync_main.py` deletes a merged branch that was cut from another feature branch: a trial merge shows that it would change nothing. |
| 3.23.0 | December 2026 | Commits on `main` refused. New `tools/protect_main.py`, which stays in the playbook, adds a small Git hook that stops a commit made directly on `main` and says how to continue; `--all` adds it to every repository of yours, and `new_project.py` adds it to new projects after the first commit. Twice in one day a skipped branch step had put a commit on `main` in repositories without hooks, and only the failed push showed it. |
| 3.24.0 | December 2026 | Presentation decks, from the six decks for Projects 7 to 12. Presentation Standards now sets the deck: the storyline agreed first, about ten slides for ten minutes plus four backups, the answer on slide 2, a finding in every title, native charts from saved outputs, one slide of limits, derived figures labelled with their arithmetic, and only the PDF published. `presentation_notes_template.md` is rebuilt as the storyline plan. New `tools/check_deck.py`, which stays in the playbook, compares a deck with its PDF: a chart label cut off in the Project 10 export was published before anyone saw it. `check_figures.py` no longer counts a PDF in `docs/` as evidence, because slides repeat the figures being checked. |
| **3.25.0** | December 2026 | Added the Short Route for take-home tests (Part II, after Phase 5): what to settle before starting, how to share out the time, what to hand in, what to skip and which two checks to run, with a one-page answer template, `templates/take_home_template.md`. From the job-readiness audit of December 2026, not yet from a real test. |

---

# Intended Audience

Although written primarily for my own work, this playbook is designed to remain useful in multiple environments.

It can be applied to:

- Portfolio projects
- Freelance engagements
- Business intelligence projects
- Product analytics
- CRM analytics
- Credit risk analytics
- Operational analytics
- Commercial analytics
- Production analytics teams

The terminology may differ across organizations, but the analytical process remains fundamentally the same.

---

# Scope

This playbook governs every stage of an analytics project, including:

- Business problem definition
- Project planning
- Data acquisition
- Data cleaning
- Exploratory analysis
- Business analysis
- Statistical analysis
- Predictive modelling
- Forecasting
- Experimentation
- Reporting
- Dashboard development
- Documentation
- Presentation
- Quality assurance
- Project publication

Domain-specific mathematical concepts, modelling techniques, and financial frameworks are intentionally documented separately in the private **analyst-knowledge-base** repository (formerly Financial Model Foundation).

This document focuses on **how analytical work should be performed**, not on teaching every analytical technique.

---

# Core Principles

Every project should satisfy these principles regardless of industry, dataset, or technology stack.

## 1. Start with the business problem—not the data.

Every analysis begins with a business question.

Data exists to answer business questions—not the other way around.

---

## 2. Select the simplest method capable of answering the question.

Sophisticated techniques should only be used when the business problem requires them.

Complexity is never an objective by itself.

---

## 3. Make every analytical decision reproducible.

Another analyst should be able to reproduce the entire project using:

- the raw data,
- documented assumptions,
- project files,
- and repository documentation.

---

## 4. Preserve evidence before modifying data.

Original data should remain recoverable.

Cleaning decisions must always be documented.

Evidence should never be destroyed for convenience.

---

## 5. Treat data quality issues as analytical findings.

Missing values, duplicates, inconsistent records, unexpected categories, and extreme observations often reveal business problems rather than analytical problems.

Investigate before removing.

---

## 6. Document assumptions before drawing conclusions.

Every assumption introduces uncertainty.

Whenever assumptions are required, explicitly document:

- why they were necessary,
- what alternatives were considered,
- and how they may influence interpretation.

---

## 7. Match the certainty of conclusions to the strength of evidence.

Strong conclusions require strong evidence.

Descriptive statistics support descriptive claims.

Experiments support causal claims.

Avoid overstating what the analysis can legitimately demonstrate.

---

## 8. Prefer transparency over unnecessary sophistication.

An interpretable solution that stakeholders understand is often more valuable than a complex solution that nobody trusts.

---

## 9. Design analyses for decision-making.

Every analysis should answer one practical question:

> **"What decision becomes easier because this analysis exists?"**

If the answer is unclear, revisit the business objective.

---

## 10. Documentation is part of the analysis.

Code explains *how* the analysis was executed.

Documentation explains *why* it was performed.

Neither should exist without the other.

---

# The Analytics Mindset

Throughout every project, continually ask four questions:

1. **What does the data show?**
2. **What does the evidence actually support?**
3. **What does the evidence not support?**
4. **What additional information would strengthen this conclusion?**

These questions encourage disciplined reasoning and help prevent unsupported conclusions.

---

# Cross-Track Thinking

Although industries use different terminology, many analytical problems share the same underlying structure.

For example:

| Domain | Business Question | Shared Analytical Pattern |
|---------|-------------------|---------------------------|
| Credit Risk | Which borrowers may default? | Estimate probability of an adverse event |
| CRM | Which customers may churn? | Estimate probability of an adverse event |
| Product Analytics | Which users may disengage? | Estimate probability of an adverse event |
| Operations | Which deliveries may be delayed? | Estimate probability of an adverse event |
| Fraud Analytics | Which transactions may be fraudulent? | Estimate probability of an adverse event |

Likewise:

| Domain | Business Objective |
|---------|--------------------|
| Credit Risk | Minimize expected financial loss |
| CRM | Protect customer lifetime value |
| Product Analytics | Improve retention and engagement |
| Operations | Improve efficiency and reduce operational risk |

Recognizing these common analytical structures makes analytical knowledge transferable across industries.

One of the objectives of this playbook is to build reusable analytical thinking rather than project-specific procedures.

---

# Relationship to the Analyst Knowledge Base

This playbook defines **how analytical work is performed.**

The accompanying **analyst-knowledge-base** documents **the analytical methods and modelling concepts themselves.**

Together they form a complementary system.

| Document | Primary Purpose |
|-----------|-----------------|
| **Data Analysis Playbook** | Workflow, documentation, reporting, communication, quality standards |
| **analyst-knowledge-base** | Statistical methods, financial concepts, predictive modelling, experimentation, forecasting, and analytical frameworks |

Whenever an advanced analytical method is required, this playbook should guide **when** and **why** the method is used, while analyst-knowledge-base provides the conceptual reference for **how** the method works.

---

# What Follows

The remainder of this playbook translates these principles into a repeatable workflow covering every stage of an analytics project—from business scoping through technical implementation, communication, publication, and continuous improvement.

The objective is simple:

> **Produce analyses that are reproducible, technically defensible, and capable of supporting better business decisions.**

---

# Part II — The Analytics Workflow

Good analytical work is rarely the result of a single brilliant insight.

It is usually the result of a disciplined process.

Every project should progress through the same structured workflow, regardless of the industry, dataset, or analytical tools involved.

Each phase has:

- a clear objective,
- defined deliverables,
- quality checkpoints,
- and an exit condition.

A phase should only be considered complete when its exit condition has been satisfied.

---

# Workflow Overview

```
Business Problem
        │
        ▼
Phase 0 ─ Scoping & Project Setup
        │
        ▼
Phase 1 ─ Data Loading, Cleaning & Exploration
        │
        ▼
Phase 2 ─ Business Analysis
        │
        ▼
Phase 3 ─ Analytical Method Selection
        │
        ▼
Phase 4 ─ Advanced Analytics & Modelling
        │
        ▼
Phase 5 ─ Reporting, Communication & Publication
```

Although projects vary in complexity, they should follow this sequence unless there is a documented reason to do otherwise.

---

# Phase 0 — Scoping & Project Setup

## Objective

Define the business problem before performing any analysis.

Poorly defined questions produce poor analyses regardless of technical ability.

---

## Key Questions

Before loading any data, answer:

- What business problem are we solving?
- Who are the stakeholders?
- Why does this problem matter?
- What decision will this analysis support?
- What does success look like?
- What assumptions already exist?
- What constraints exist?

---

## Standard Tasks

### Business Understanding

Document:

- Business context
- Stakeholders
- Objectives
- Success criteria
- Known risks
- Expected deliverables

`PROJECT_INFO.md` is the project charter. It is the one place where these scoping decisions are recorded.

---

### Decision Rules for Experiments

When the project tests a change (an A/B test or another controlled experiment), the rules for reading the result are fixed and written into `PROJECT_INFO.md` before the data is downloaded or examined.

Record:

- Primary metric (one only), secondary metrics and guardrail metrics
- Hypotheses and whether each test is one-sided or two-sided
- Significance level (α)
- Minimum effect of interest (δ), or a statement that no business threshold could be justified
- What each possible result means for the decision, including "collect more evidence"
- Whether a guardrail can block the decision or is exploratory only
- Planned exclusions and sensitivity checks
- A statement of whether the author had seen published results for the same dataset

Rules written after seeing the data can be adjusted, even unintentionally, to fit the result. If a rule has to change later, record the change and the reason in the charter's revision history and report it in the findings.

### Analysis Rules for Observational Projects

A project that compares groups without a randomised change (funnel segments, cohorts, customer types) still fixes its rules before any query or notebook returns outcome data, in the charter's Analysis Rules section:

- Minimum size of each rate's denominator before a segment is compared
- How many comparisons are corrected together, and the correction used (Principle 4 → Reporting Statistical Results)
- The size of difference worth acting on, and how it combines with the correction
- The blinding statement

Each rule records its value and its reason. Where a value is a judgement with no cost or business data behind it, the reason says so.

---

### Project Setup

Write a few lines of scope first (the question and decision, what the project must cover, what is out of scope), then create the project with `tools/new_project.py`, which builds the structure in Part V → Repository Standards from the templates. Add `--module <name>` when a Project-Type Module fits, and `--sql-engine duckdb` when downloaded files are queried with DuckDB. Run it with `--dry-run` first.

---

### Environment

Configure:

- Git repository
- Virtual environment
- Dependencies
- Environment variables, when the project reads any (`.env`, not committed, with a committed `.env.example` listing the variable names without values; neither file is kept when the project reads no settings)
- Database connection, tested with the Quick Start's command for the engine; its version, date and result go in the Phase 0 document
- Folder structure

---

### Documentation

Create an initial README containing:

- Business problem
- Objectives
- Scope
- Planned workflow
- Repository structure
- Expected deliverables

---

## Deliverables

- Repository created
- Environment configured
- README initialized
- Business problem documented
- Stakeholders identified
- Decision rules recorded (experiments), or Analysis Rules recorded (observational projects), before any outcome data

---

## Exit Condition

Proceed only when:

- Business question is clearly defined.
- Success criteria are agreed.
- For experiments, decision rules are recorded before data access.
- Project structure is complete.
- Required data has been identified.

---

# Phase 1 — Data Loading, Cleaning & Exploration

## Objective

Understand the data before attempting to answer business questions.

The purpose of exploratory work is not to produce insights.

It is to understand the evidence available.

---

## Step 1 — Acquire Data

Load data into the analytical environment.

Possible sources include:

- SQL databases
- CSV files
- APIs
- Cloud warehouses
- Excel workbooks
- Parquet files
- DuckDB
- Spark

Document:

- Source
- Extraction date
- Refresh frequency
- Ownership
- Licence and terms of use
- Original publisher, where the data was re-uploaded by someone else

### Data Provenance

When the data arrives as a file, record its SHA-256 checksum at download and check it again before every load. A matching checksum shows that the file being analysed is the same file that was documented. A loading notebook should stop if the checksum differs.

Record the checksum, file name, download date and row count in the README and the Phase 1 document.

When the data stays in a warehouse and is queried in place (for example a BigQuery public dataset), there is no file to checksum. Record a snapshot of the source tables instead: each table's name, row count and last-modified time, saved as `data/raw/WAREHOUSE_SNAPSHOT.csv` on the first run and committed. The loading notebook compares the tables with the snapshot on every run and stops if a table was added, removed or changed size. A new last-modified time with the same row count is reported, not stopped, because the source may have been rewritten without changing its contents. `new_project.py --source bigquery` sets this up, together with a `data/raw/SOURCE.txt` to fill in (source, publisher, terms of use, date accessed, coverage) and a byte cap on every query (`BQ_MAX_BYTES_BILLED` in `.env`), so a mistaken query fails instead of using quota.

### Dataset Library

Raw data for portfolio projects is kept outside the project repositories, in `~/datasets/`:

- **One folder per source, not per project.** Project numbers change, and one source can serve more than one project.
- **Recorded at download, before the data is opened:**
  - `SOURCE.txt`: where the data came from, the download date, the licence or terms, and any citation the licence requires
  - `SHA256SUMS.txt`: the output of `shasum -a 256` on every data file
- **An index, `~/datasets/DATASETS.md`,** lists each folder, the project it is planned for, its licence and whether the raw files may be published.

For downloaded files, `new_project.py --data ~/datasets/<source>` checks every checksum, copies the two provenance files into `data/raw/` and links the data files there. The provenance files are committed. The data files are not: `data/raw/*` is in `.gitignore`, and some sources forbid republishing the data at all. Notebooks read from `data/raw/`, so no path to `~/datasets` is written into the code, and anyone who places the files in `data/raw/` can re-run the project.

When a source updates its files, download them into a new folder (for example with the release or date in its name) rather than overwriting the old one, so a finished project can still be re-run against the data it used.

### Raw and Clean Layers

Keep two layers of the data:

- **Raw layer.** The source loaded unchanged. When the load would otherwise convert or reject values, load every column as text so nothing is altered before it has been profiled. The raw layer is never edited.
- **Clean layer.** Built from the raw layer by a script (for example a `CREATE TABLE ... AS SELECT` statement or a notebook), with types applied and any flag columns added.

Make loads repeatable: re-running a load replaces the table rather than appending to it, so either layer can be rebuilt from the repository at any time.

---

## Step 2 — Profile the Dataset

Before modifying anything, understand the dataset.

Minimum profiling includes:

- Row count
- Column count
- Variable types
- Missing values
- Duplicate records
- Cardinality
- Target balance
- Summary statistics

In a DuckDB project, `tools/profile_data.py` covers all of these except target balance for one table, and the loading notebook calls it. It cannot know what a column means, so three things stay written by hand in the project's SQL: values outside the documented range, the meaning of each code, and the same checks by group (by year or by file, say). A code for "missing" shows as a maximum held by many rows with a gap below it: in Project 12, a debt-to-income ratio of 999 on 8,097 loans, with 65 the next value down.

The saved profile is published with the project. The script shows values only for categories and measurements, and counts only for free text and identifiers; list any other column with personal data in `private`, and read both tables before committing them.

---

## Step 3 — Assess Data Quality

Evaluate:

- Missing values
- Invalid values
- Outliers
- Duplicate observations
- Inconsistent categories
- Impossible combinations
- Data leakage
- Timestamp integrity

Treat each issue as an analytical investigation.

Never assume it is simply "dirty data."

---

## Step 4 — Clean the Data

Every cleaning decision must answer four questions:

1. What problem exists?
2. How common is it?
3. What action was taken?
4. Why was that action appropriate?

Cleaning actions include:

- Standardization
- Type conversion
- Deduplication
- Missing value treatment
- Outlier handling
- Feature correction

Never silently:

- delete rows,
- remove columns,
- cap values,
- impute observations.

Document every decision.

Prefer flagging unusual records with a flag column over removing them. The decision to exclude belongs in the analysis, where it can be tested as a sensitivity check.

### Reconcile Raw and Clean

After building the clean layer, compare it with the raw layer:

- Row counts
- Distinct keys
- Category counts
- Totals of numeric columns
- Counts of values that failed type conversion
- Date range: parsed dates fall inside the period the source documents, and they run in the same order as any ordered key (invoice or ID numbers); the notebook template's `check_dates` (or `check_dates_sql`, inside DuckDB) stops on either

Set the date format or locale explicitly at import. A date read in the wrong format can still load as a valid date with day and month swapped, and only days 1–12 survive; the rest arrive blank. A row count that drops sharply when blank dates are removed is a sign of this, not a cleaning result.

Every difference must be explained by a logged cleaning decision. Record the reconciliation result in the cleaning log.

---

## Step 5 — Build Supporting Documentation

During cleaning, begin:

- Data Dictionary
- Project Glossary
- Cleaning Log
- Assumption Register

Documentation should evolve alongside the analysis—not afterward.

---

## Step 6 — Exploratory Data Analysis

Explore:

- Distributions
- Relationships
- Trends
- Segments
- Correlations
- Business patterns

The objective is to generate hypotheses—not conclusions.

Choose each plot with Chart Selection (Part IV). In EDA the usual relationships are distribution (histograms, box plots), correlation (scatterplots) and change over time (lines).

---

## Deliverables

- Raw and clean data layers
- Provenance record (source, licence, checksum)
- Raw-to-clean reconciliation
- Data dictionary
- EDA notebook
- Cleaning documentation
- Initial observations

---

## Exit Condition

Proceed only when:

- Dataset quality is understood.
- Cleaning decisions are documented.
- Variables are interpretable.
- Major data risks have been identified.

---

# Phase 2 — Business Analysis

## Objective

Translate business questions into measurable analytical questions.

At this stage, focus on understanding **what happened**, **where it happened**, and **to whom it happened**.

Avoid prematurely building predictive models.

---

## Typical Activities

- KPI development
- Segmentation
- Aggregation
- SQL analysis
- Cohort analysis
- Funnel analysis
- Trend analysis
- Cross-tabulation
- Business rule evaluation

---

## Guiding Questions

Examples include:

- Which customers generate the most revenue?
- Which borrower groups default most frequently?
- Which products underperform?
- Where is revenue concentrated?
- Which operational process creates delays?

---

## Deliverables

- Business findings
- Visualizations, each chart type chosen with Chart Selection (Part IV)
- Supporting SQL
- Initial recommendations

---

## Exit Condition

Proceed only when:

- Primary business questions have been answered descriptively.
- Remaining questions require deeper analytical methods.

---

# Phase 3 — Analytical Method Selection

## Objective

Choose the simplest analytical method capable of answering the remaining business question.

This phase exists to prevent unnecessary complexity.

Models should never be selected because they are fashionable or technically impressive.

They should be selected because they answer the question.

---

## Method Selection Framework

| Business Question | Appropriate Methods |
|-------------------|---------------------|
| What happened? | Descriptive statistics, KPIs, dashboards, SQL |
| Where is the problem? | Segmentation, cohorts, trend analysis, correlation |
| Is the difference meaningful? | Hypothesis testing, confidence intervals, ANOVA, Chi-square |
| What is likely to happen? | Predictive modelling |
| When will it happen? | Forecasting, Survival Analysis |
| Did the intervention work? | A/B Testing, Quasi-experiments |
| What happens under uncertainty? | Scenario Analysis, Monte Carlo Simulation |

---

## Decision Checklist

Before selecting a method, ask:

- What decision depends on this analysis?
- What evidence is required?
- What assumptions does this method introduce?
- Can a simpler method answer the question?
- Will stakeholders understand the results?

If the answer to the final question is "no," reconsider the approach.

---

## Deliverables

- Selected analytical method
- Method justification
- Assumption register
- Validation plan

---

## Exit Condition

Proceed only when the selected method has been justified and documented.

---

# Phase 4 — Advanced Analytics & Modelling

## Objective

Apply advanced analytical methods only when descriptive analysis cannot fully answer the business question.

---

## Typical Activities

Depending on the problem, Phase 4 may include:

### Statistical Inference

- Hypothesis testing
- Confidence intervals
- ANOVA
- Chi-square tests
- Non-parametric tests

---

### Predictive Analytics

- Logistic regression
- Linear regression
- Decision trees
- Random forests
- Gradient boosting
- Classification models

---

### Forecasting

- Time-series decomposition
- ARIMA / SARIMA
- Exponential smoothing

---

### Customer Analytics

- RFM segmentation
- Churn modelling
- Customer lifetime value
- Revenue-at-risk analysis
- Survival analysis

---

### Risk Analytics

- Credit scoring
- Probability of default
- Behavioural segmentation
- Composite risk scores

---

### Experimentation

- A/B testing
- Controlled experiments
- Difference-in-differences
- Uplift modelling

---

## Model Development Workflow

```
Business Question
        │
        ▼
Method Selection
        │
        ▼
Feature Engineering
        │
        ▼
Model Development
        │
        ▼
Validation
        │
        ▼
Business Interpretation
        │
        ▼
Recommendation
```

---

## Deliverables

- Analytical model
- Validation results
- Assumptions
- Limitations
- Business interpretation

---

## Exit Condition

Proceed only when:

- Outputs have been validated.
- Assumptions are documented.
- Limitations are understood.
- Business implications are clearly explained.

---

# Phase 5 — Reporting, Communication & Publication

## Objective

Transform analytical work into decision-ready deliverables.

A technically excellent analysis has little value if stakeholders cannot understand or act upon it.

---

## Order of Work

1. Write the executive summary first. It holds the findings, figures and recommendation in their final wording.
2. Build the README, dashboard text and presentation from the executive summary, so every deliverable says the same thing.
3. Draw the README's finding charts in `notebooks/05_report_charts.ipynb`, and plan the dashboard before building it (Part V → Dashboard Build Standards).
4. For a project that gets a deck, agree the storyline in `docs/presentation_notes.md`, build the deck, and add its PDF (Presentation Standards).
5. Before making the repository public, scan the full Git history for secrets (not only the current files) and run every notebook from a restarted kernel.
6. Once the repository is public, fill in its GitHub About box (description, project page link, topics) and `docs/published_surfaces.md`.

---

## Standard Deliverables

See Part V → Standard Deliverables.

---

## Final Quality Review

Before publication, confirm that:

- Business questions have been answered.
- Evidence supports every conclusion.
- Assumptions are documented.
- Results are reproducible.
- Documentation is complete.
- Deliverables are internally consistent.
- Every figure on the page, README and dashboard matches the output it comes from (checked with `tools/check_figures.py`, not by eye).
- Each metric's name matches its definition: a rate is not a share, revenue lost is not revenue at risk, and a margin states which costs it deducts.
- Every figure not computed from the project's data (a benchmark, an industry rate) has a linked source, or is removed.
- Every surface in `docs/published_surfaces.md` shows the same figures (see Published Surfaces).
- Each chart's type matches the relationship it shows (see Chart Selection).

---

## Exit Condition

The project is complete only when another analyst could reproduce the analysis and a business stakeholder could confidently act on its findings.

---

# Short Route — Take-Home Tests

An employer's take-home test gives a few hours or days, one dataset and a question. The five phases are too long for it, but the standards behind them still apply. This route keeps the parts a reviewer notices and drops the rest. It has not yet been used on a real test: after the first one, correct it.

## Before starting

- Read the brief twice. Write down the question, the decision behind it, what must be handed in, the deadline and the hours allowed.
- Send all clarifying questions in one message, early. If no answer comes, state the assumption and continue.
- Check the rules on AI tools and outside help, and follow them. If the brief is silent, say what was used (Principle 9).
- Keep the brief, the data and the answer in a private folder, `~/take-homes/<company>/`. Never publish them: they belong to the employer (Security Standards → Client Work).

## How to spend the time

| Share | Step | Comes from |
|---:|---|---|
| 10% | Plan: the question, one row of the answer, the two or three analyses that would answer it | Phase 0 |
| 25% | Load and check: row meaning, duplicate keys, missing and impossible values, dates, row counts around each join | Phase 1 |
| 35% | Analyse: the simplest method that answers the question, with every rate shown beside its denominator | Phases 2 to 4 |
| 20% | Write the answer first, then the findings, assumptions and limits | Phase 5 |
| 10% | Check: rerun from a fresh kernel, recompute the main figure another way, read the brief again | Principle 7 |

Protect the last two rows. A clear answer to the question beats a second model.

Stop at the time allowed and state the hours truthfully. Work left undone goes under next steps, in order of value.

## What to hand in

- The answer on one page, from `templates/take_home_template.md`, unless the brief asks for another format.
- One notebook or SQL file that runs from top to bottom.
- One or two charts, each chosen with Chart Selection (Part IV).

## What to skip

`new_project.py`, the phase documents, a dashboard and a project page, unless the brief asks for one of them.

## Checks

From `~/analytics-playbook`:

- `python3 tools/check_notebooks.py --execute ~/take-homes/<company>/<file>.ipynb`
- `python3 tools/check_figures.py ~/take-homes/<company> --text README.md`, with the answer saved as `README.md`

---

# Project-Type Modules

The workflow above applies to every project. A module adds the checks that one type of project needs at each phase, learned from a finished project. A module is written only after a project of that type is complete, and points to the general standard instead of repeating it. `new_project.py --module <name>` copies a module's items into each phase document's Exit Checklist as boxes to tick (`--list-modules` lists the names), so they are checked like any other exit item. Method detail (formulas, worked examples) belongs in the matching track of the analyst-knowledge-base repository.

## Experiment (A/B test), from Project 9

Method detail: analyst-knowledge-base `05-product-analytics/04-experimentation-ab-testing.md` and `07-advanced-experimentation.md`.

**Phase 0**
- Fix the Decision Rules for Experiments (Phase 0) before the data is downloaded.
- Name the unit of randomisation (user, session, account) and make the unit of analysis the same.
- Work out the smallest effect the available sample can detect at the chosen α and power. If it is larger than the minimum effect of interest, say so before analysing.
- Where the data allows, add monetisation guardrails next to retention (payer conversion, spend per user, ad impressions per user), so a retention win is not a revenue loss.

**Phase 1**
- Each unit is assigned once and appears in one group only.
- Run the sample ratio test before reading any outcome (Principle 4 → Reporting Statistical Results).
- Confirm how each outcome flag is defined in the source (for example, what "retained on day 7" counts) and the period it covers.

**Phase 2**
- Describe the groups only by variables fixed at or before assignment.
- Report guardrail metrics beside the primary metric, marked as blocking or exploratory as the charter says.

**Phase 4**
- Compare everyone as assigned (intent-to-treat). Never split by a variable the treatment could change, such as activity after assignment.
- Report the effect size with its confidence interval before the p-value, and the primary comparison separately from exploratory ones.
- State how long the test ran and whether a novelty effect could explain an early difference.

**Phase 5**
- Report the result as the decision the charter's rules give, including "collect more evidence", and report the sample ratio test.

## Credit Risk, from Project 8

Method detail: analyst-knowledge-base `04-credit-risk/`.

**Phase 0**
- Define default before looking at default rates: the event (for example 90+ days past due, charge-off or repossession), the observation point and the outcome window. Write it into `PROJECT_INFO.md`; every rate in the project uses it.
- Name the unit (borrower, loan or account) and the population exclusions.
- List the money fields the data has (balance, limit, recoveries, losses). Without them, say in the charter that expected loss cannot be computed, rather than building a proxy and calling it exposure.

**Phase 1**
- Treat sentinel values (96 and 98 in late-payment counts, all nines for a missing score) as codes: flag them and keep them out of averages.
- Keep a large block of missing values (missing income, say) as its own category instead of imputing it, and report its default rate.
- Flag impossible values (age 0, utilisation above any plausible limit) and record each decision in the cleaning log.

**Phase 2**
- Report every default rate with its numerator and denominator, and flag segments too small to trust.
- Keep late-payment measures separate from the default target. A share of borrowers with a 90+ day late payment on record is not a default rate unless default is defined that way.
- Check that rates move in the expected order across ordered bands (age, income, utilisation) and explain any band that does not.

**Phase 4**
- Split the data before designing bins, cut-offs, tiers or overrides, and design them on the training part only. Rules set on all the data make the test-set result optimistic.
- When the data has dates, validate on a later period (out-of-time) as well as a random hold-out.
- Report AUC and Gini with the confusion matrix, recall and precision at the threshold used, and check calibration before calling any score a probability of default. Class weighting changes the scores' scale.
- Compute expected loss (PD × LGD × EAD) only from real balances and losses. Measure LGD only on defaults that have been resolved.
- A tier or profile built by looking at who defaulted describes past default; it is not a prediction (Principle 4 → Predictive Claims).

**Phase 5**
- State the default definition beside the first default rate in every published surface.

## Product Analytics (event data), from Project 10

Method detail: analyst-knowledge-base `05-product-analytics/06-funnel-activation-analysis.md` and `09-event-data-ga4.md`.

**Phase 0**
- Name the unit before any count: event, session or user. In a GA4 export a session is a `user_pseudo_id` and `ga_session_id` pair, and one person on two browsers or devices counts as two users.
- Define the funnel in the charter: the steps in order, what counts as reaching a step (an event in the same session, no earlier than the previous step), and the denominator of each step's rate (sessions reaching the previous step).
- Define segments only by what is known when the session starts (device, traffic medium, new or returning). Name the traffic-source field and why: the session's own medium and the user's first-acquisition medium answer different questions.
- Fix the Analysis Rules for Observational Projects (Phase 0) before any funnel figure: the step where segments are compared, the minimum segment size, the correction, the gap worth acting on, and any sensitivity window (peak trading weeks) by date.
- For data queried in a warehouse, use `new_project.py --source bigquery` (byte cap on every query) and copy only the fields used into a raw layer, so profiling does not rescan the source tables.

**Phase 1**
- Count events without the session key before building sessions.
- Measure how far funnel events within a session are logged out of order, and set the ordering tolerance from that evidence.
- Treat placeholder values (`<Other>`, `(data deleted)`, `(not set)`) as codes: count them, report them descriptively, and keep them out of the corrected comparisons.
- Count sessions that reach a later step without the step before it (checkout with no cart event). The data rarely shows whether the step was skipped or not recorded, so plan a sensitivity funnel with that step optional.
- State the time zone of event dates, and assign a session that crosses midnight to the day of its first event.
- Before reporting revenue, check purchases for missing or repeated transaction IDs and for zero-revenue orders.

**Phase 2**
- Report each step's conversion with its numerator and denominator. Rank steps by sessions lost, with the drop-off rate beside it: the step with the highest drop-off rate is not always the one that loses the most sessions.
- Report the sensitivity funnel beside the ordered funnel. If they rank the steps differently, treat the difference as a tracking question.
- Compare segments at the step the charter names; gaps at other steps are exploratory.
- For retention, define cohort entry (for example a `first_visit` event in the window) and show how many cohorts each later week rests on.

**Phase 4**
- Sessions from the same user are not independent. Use standard errors clustered by user (for a difference in proportions, a regression of the 0/1 outcome on the segment flag with cluster-robust errors), and report the naive and clustered errors and their ratio.
- Correct the whole comparison family together, and count a gap only when it meets both the adjusted significance and the gap worth acting on.
- Run the sensitivity checks fixed in Phase 0 and report whether each gap that met the rules still does; they do not replace the primary result.

**Phase 5**
- A segment gap in event data is a group comparison (Principle 4, level 4), not the effect of a change. Recommend where to test and for whom, with any tracking checks to run first, and leave the size of the gain to the A/B test.
- When the data is a sample or obfuscated (as Google's GA4 demo export is), say beside the first figure that figures describe the sample.

## CRM (customer transactions, no contract), from Project 11

Method detail: analyst-knowledge-base `06-crm-analytics/` (`01-rfm-segmentation.md`, `05-probabilistic-clv.md`, `07-clustering-segmentation.md`, `03-customer-value-revenue-risk.md`, `06-campaign-measurement.md`) and `05-product-analytics/02-cohort-retention-modeling.md`.

**Phase 0**
- Define the customer and the purchase before any count. A customer is a customer ID; rows without one stay in business totals, are left out of customer analysis, and their share of rows and revenue is reported. A purchase is a buying occasion (for example a customer-day with at least one valid product line), not an invoice: one basket split across invoices would inflate frequency and create gaps of zero days. Plan a sensitivity check with purchases counted as invoices.
- Define net customer revenue: product lines bought, minus cancellations, each in the window the metric uses. Fees, postage and adjustments are not product lines.
- Fix the reference date (the day after the last transaction), the RFM window and how recency is measured as rules, so they hold if Phase 1 finds a different last day.
- Score RFM with cut-offs on the values, so equal values share a score; ranking functions such as `NTILE` split identical customers across scores. Fix the segment map, with an action and an owner for each segment, before any customer is scored.
- Without a contract, leaving is never observed. Name the measure for what it is ("inactive", "more likely gone than active"), never "churned", and set any inactivity threshold from the data by a rule written now (which customers' gaps, which percentile, which gaps are complete enough to count).
- For a purchase model, fix the calibration period, the holdout, the pass mark and the fallback before fitting. Prefer MBG/NBD to BG/NBD: BG/NBD gives every one-time buyer P(alive) = 1, however long they have been silent. For Gamma-Gamma, fix the check of its assumption (spend per purchase unrelated to how often a customer buys, |r| below a set limit) and its fallback.
- Choose value-risk grid axes that are not built from each other: predicted customer value already contains P(alive), so a grid of predicted value against 1 − P(alive) leaves the high-value, high-risk cell empty by arithmetic. Define revenue at risk as an upper bound and say so in the charter.
- For clustering, use behaviour that RFM does not (order size, tenure), and fix the rule for choosing k (stability across seeds and bootstrap samples, a minimum cluster size, then silhouette) and the fallback to RFM if no k is stable.
- Flag the largest customers by a rule set now (for example the top 1% by revenue), keep them in the results, and list the results to rerun without them.

**Phase 1**
- Check dates against the documented range and against invoice order (the notebook template's Date Check). The withdrawn project on this data read month-first dates day-first.
- Look for overlapping source files or sheets covering the same days, and for lines repeated exactly. Flag copies rather than deleting them, and log the decision.
- Pair cancellations with the purchase they reverse (same customer, product, quantity and price, dated no later) and leave both out of purchases and order values; an unpaired cancellation still reduces net revenue. Without pairing, a fully cancelled order counts as a purchase with no sale behind it.
- List stock codes that are not products (postage, fees, bad-debt adjustments) from the code and description, and keep them out of customer measures.
- Report the share of rows and revenue without a customer ID, and count customers recorded in more than one country.

**Phase 2**
- Leave partial months out of trend charts and cohort cells, and keep them in customer totals.
- Customers who bought before the data starts appear as new in its first months. Treat the first cohorts as a warm-up group and leave them out of comparisons between cohorts.
- Leave cohort cells not yet observed blank, not 0%, and flag cohorts and segments below the minimum size.
- Report repeat-customer and retention rates with Wilson intervals; with segments built from R, F and M, a significance test between them on R, F or M would be circular.
- Report revenue concentration (the top 1%, and the share held by the top segment) beside segment sizes.

**Phase 4**
- Check the purchase model on the holdout against the pass mark before using P(alive) or expected purchases, then refit on the full period for the final scores. If it fails, apply the fallback and report it.
- Check the library's default priors on simulated data with known parameters before relying on its estimates, and hand-check one customer's expected purchases and order value from the formulas.
- Use the model only as far ahead as it was tested: set the customer value horizon to the holdout length.
- Compare any simple inactivity rule with P(alive), and report where they disagree and which one passed a holdout check.
- Compare clusters with RFM segments (cross-tab and ARI) and say plainly whether clustering found a group RFM misses.
- Rerun the results listed in Phase 0 without the largest customers and with purchases counted as invoices, and report whether each keeps its direction and rough size.

**Phase 5**
- Report P(alive), customer value and revenue at risk as model estimates, and revenue at risk as an upper bound, with its sensitivity to the purchase definition beside it.
- Segment actions are standard CRM practice, not findings. The data shows where revenue and risk sit; whether a contact changes behaviour needs a holdout test, so recommend what to test, not the gain.

---

# Part III — Analytical Standards

Analytical work is more than applying statistical techniques or producing dashboards.

It is the disciplined process of selecting appropriate methods, generating reliable evidence, validating findings, and communicating conclusions at the appropriate level of certainty.

This section establishes the standards that govern analytical reasoning throughout every project.

These standards apply regardless of industry, programming language, or analytical tool.

---

# The Analytical Decision Framework

Every analysis should begin by answering one question:

> **What decision will this analysis support?**

The business decision determines:

- the analytical question,
- the evidence required,
- the method selected,
- and the confidence with which conclusions can be communicated.

The framework is intentionally sequential.

```
Business Decision
        │
        ▼
Analytical Question
        │
        ▼
Evidence Required
        │
        ▼
Method Selection
        │
        ▼
Validation
        │
        ▼
Business Recommendation
```

Skipping any step weakens every step that follows.

---

# Principle 1 — Let the Business Question Drive the Method

Methods should be selected because they answer the business question—not because they are technically sophisticated.

For example:

| Business Question | Appropriate Method |
|-------------------|--------------------|
| What happened? | Descriptive analysis |
| Where is the problem? | Diagnostic analysis |
| Is the difference meaningful? | Statistical inference |
| What will happen? | Predictive modelling |
| What happens under different assumptions? | Scenario analysis |
| Did the intervention work? | Experimental or causal analysis |

The simplest method capable of answering the question should always be preferred.

---

# Principle 2 — Separate Observation from Explanation

Data often reveals patterns.

Patterns do not automatically explain themselves.

For example:

Observed:

> Borrowers with higher revolving utilization recorded higher default rates.

Supported conclusion:

> Higher revolving utilization was associated with higher observed default rates.

Unsupported conclusion:

> Higher utilization causes borrowers to default.

Unless causal evidence exists, describe relationships—not causes.

---

# Principle 3 — Evidence Before Assumptions

Every recommendation should be traceable to analytical evidence.

Evidence may include:

- SQL output
- Summary statistics
- Statistical tests
- Predictive models
- Experimental results
- Visualizations

Whenever assumptions are introduced, they should be documented separately from observed evidence.

Readers should always know:

- what was measured,
- what was inferred,
- what was assumed.

---

# Principle 4 — Match the Strength of the Claim to the Strength of the Evidence

The certainty of analytical language should never exceed the certainty of the supporting evidence.

This playbook defines six evidence levels.

| Level | Evidence | Appropriate Language |
|--------|----------|----------------------|
| 1 | Direct observation | recorded, measured, represented |
| 2 | Group comparison | higher than, lower than |
| 3 | Association | associated with, linked to |
| 4 | Statistical inference | statistically significant |
| 5 | Prediction | predicted probability |
| 6 | Causal evidence | caused, resulted in |

Claims should never exceed the highest level supported by the analysis.

`tools/check_figures.py` lists every sentence in the README, project page and executive summary that uses causal or predictive wording ("causes", "drives", "led to", "because of", "predicts" and similar), unless the sentence negates or conditions it. Each one is reviewed against the levels above: keep it if the evidence reaches that level, otherwise rewrite it as an association.

### Predictive Claims

A claim that a variable or segment *predicts* an outcome (level 5) needs two things:

- Every input was known before the outcome happened. A feature recorded at or after the outcome (tenure at churn, a flag set when an account closed) leaks the answer into the prediction.
- Performance was measured on data the model or rule did not see while it was built: a hold-out set, or a later time period.

A segment defined using the outcome, or using variables shaped by it, describes the outcome. It does not predict it. Report it as "customers in this profile churned at X%", not as a high-risk group identified in advance.

### Reporting Statistical Results

- **Effect size first.** Report the size of the difference and its confidence interval, then the p-value. "Statistically significant" on its own says nothing about how large the difference is.
- **Practical significance.** State whether the effect is large enough to matter for the decision, against a threshold set before the analysis where possible.
- **Multiple comparisons.** When many segments, metrics or cut-offs are tested, some will pass by chance. Decide the primary comparison in advance; treat the rest as exploratory, or apply a correction (Bonferroni, or Benjamini-Hochberg for many tests) and say which.
- **No conditioning on what the treatment changed.** In an experiment, do not split or filter by a variable measured after assignment (activity, rounds played, whether a user reached a feature). The treatment can change who is in each group, so the comparison is no longer randomised. Compare everyone as assigned (intent-to-treat).
- **Balance before outcomes.** Check the split between groups (a sample ratio test) before reading any outcome.

---

# Evidence Calibration Examples

| Weak Statement | Better Statement |
|----------------|------------------|
| Month-to-month contracts cause churn. | Month-to-month customers recorded the highest observed churn rate. |
| High utilization causes default. | Higher utilization was associated with higher observed default rates. |
| The campaign increased sales. | Sales increased following the campaign. Experimental analysis would be required to establish causation. |

---

# Principle 5 — Treat Data Quality as Evidence

Unexpected observations frequently reveal business issues rather than analytical problems.

Examples include:

- missing values,
- duplicated records,
- inconsistent categories,
- unexpected timestamps,
- extreme observations.

Before correcting any issue, determine whether it reflects:

- genuine business behaviour,
- operational process failure,
- data collection problems,
- or legitimate variation.

Cleaning should preserve analytical evidence whenever possible.

---

# Principle 6 — Design Metrics Before Building Models

Business decisions rely on metrics—not algorithms.

Before developing a predictive model, clearly define:

- business objective,
- success metric,
- operational definition,
- calculation method,
- interpretation,
- limitations.

A well-designed metric often delivers more business value than a sophisticated model.

---

# Business Metric Design Framework

Every important metric should answer these questions.

| Question | Example |
|----------|---------|
| What is being measured? | Customer retention |
| Why is it important? | Revenue protection |
| How is it calculated? | Retained customers / starting customers |
| What is one unit? | One customer (not one order or one order line) |
| What is the denominator? | Customers active at the start of the period |
| Over what time window? | Calendar month |
| In what units or currency? | Percentage of customers |
| What assumptions exist? | Active customer definition |
| What are the limitations? | Doesn't measure customer satisfaction |
| How will decisions change? | Identify segments requiring retention efforts |

Metrics should exist because they support decisions—not because they are easy to calculate.

A rate and a share are different metrics. A rate divides by the group's own size (churned customers ÷ customers on that contract); a share divides by the total (that contract's churned customers ÷ all churned customers). Name each one by what it divides by.

---

# Principle 7 — Validate Before Interpreting

Analytical outputs should never be interpreted before they have been validated.

Validation depends on the analytical method.

Examples include:

| Analysis Type | Validation |
|---------------|------------|
| SQL | Row counts, reconciliation |
| Dashboard | Manual KPI verification |
| Statistical model | Assumption checks |
| Predictive model | Hold-out evaluation, cross-validation |
| Forecast | Back-testing |
| Experiment | Balance checks, statistical testing |

Validation is part of the analysis—not an optional final step.

### Plausibility Checks

A result can pass every technical check and still be wrong. Before interpreting, check that values behave as the business would expect.

| Check | How | Failure it catches |
|-------|-----|--------------------|
| Joins | Joined values should vary with what drives them (for example, cost with distance). Check the correlation or a scatter plot before using a joined value | A join that attaches unrelated records |
| Filters | Check the row count after every join and filter with the notebook template's `check_rows`, which stops unless the change matches the count logged for that step | A filter described in a comment but never applied |
| Additive totals | Sums such as revenue or order counts, split by group or period, add back to the overall total | Rows lost or double counted in a join or filter |
| Distinct counts | Counts are whole numbers and are never summed across groups or periods: the same customer can appear in several months, so monthly distinct customers do not add up to total customers. Count distinct over the full scope instead | Fractional "customer counts" from `1/COUNTIF`; totals inflated by summing monthly distinct counts |
| KPI scope | A KPI is calculated over the same rows its label describes | A KPI averaged over a Top N filter |
| Dates | Monthly counts follow the documented period with no unexplained gaps or spikes | A date import error |
| Extreme values | Any result far outside the rest is investigated before it is reported as a finding | A data or join error presented as a business problem |

The checks live in the last section of each analysis notebook, which re-reads the saved tables, prints each check with True or False and stops if one fails. A reviewer sees what was checked, and `check_phase.py` runs them again at the end of every phase. `templates/notebooks/analysis_template.ipynb` has the section, with a check to adapt for totals, distinct counts and dates and a list of the most extreme values.

---

# Principle 8 — Communicate Business Meaning

Stakeholders rarely care about statistical techniques.

They care about decisions.

Instead of reporting only:

> AUC = 0.83.

Explain:

> At the chosen threshold, the model flagged 72% of the borrowers who went on to default, and about one in five flagged borrowers did default. That is a short list for manual review that still covers most of the losses.

Avoid accuracy when the outcome is rare. If 6.7% of borrowers default, a model that predicts "no default" for everyone is 93% accurate and catches no one. Report recall and precision at a stated threshold instead.

Every analytical result should conclude with its business implication.

---

# Principle 9 — Treat AI-Assisted Work as Unverified Until Checked

AI tools write figures and conclusions that read as correct whether or not they are. Treat their output as the work of a new colleague: useful, and checked before it is trusted.

- Trace every figure an AI tool writes to the output that computed it.
- Ask the tool to verify against the files, not from memory or earlier conversation.
- Have claims checked by a step that did not write them: a script, a second review, or a re-run.
- Record in the phase document which parts were AI-assisted and how they were verified.

The standard is the same as for any analyst's work: nothing is published until it has been checked against the evidence it claims to come from.

---

# Analytical Thinking Across Domains

Although industries differ, many analytical problems share identical structures.

| Domain | Typical Question |
|----------|-----------------|
| Credit Risk | Which borrowers may default? |
| CRM | Which customers may churn? |
| Product Analytics | Which users may disengage? |
| Marketing | Which campaign performs best? |
| Operations | Which deliveries are most likely to be delayed? |

The variables differ.

The analytical reasoning does not.

Strong analysts recognize these transferable patterns.

---

# Standard Analytical Workflow

Every major analysis should follow the same reasoning process.

```
Business Problem

↓

Business Question

↓

Business Metric

↓

Evidence Required

↓

Method Selection

↓

Analysis

↓

Validation

↓

Interpretation

↓

Recommendation

↓

Communication
```

Each step should be documented before moving to the next.

---

# Analytical Standard

Throughout every project, continually ask:

1. What does the data show?
2. What assumptions have been introduced?
3. What evidence supports this conclusion?
4. What evidence would strengthen this conclusion?
5. What business decision becomes easier because this analysis exists?

These questions define the analytical standard expected throughout this playbook.

---

# Part IV — Communicating Analytical Work

Analysis creates value only when its conclusions are understood and acted upon.

A technically excellent model that no stakeholder trusts is less valuable than a simple analysis that supports a better business decision.

Communication is therefore part of the analytical process—not something performed after it.

---

# Communication Principles

Every analytical deliverable should satisfy five objectives.

1. Explain the business problem.
2. Present trustworthy evidence.
3. Communicate appropriate certainty.
4. Recommend practical actions.
5. Enable informed decision-making.

If a stakeholder cannot answer:

> "What should we do next?"

then the communication is incomplete.

---

# Know Your Audience

Different audiences require different levels of detail.

| Audience | Primary Interest |
|-----------|------------------|
| Executive | Decisions, risks, recommendations |
| Business Manager | KPIs, trends, business impact |
| Technical Analyst | Methods, assumptions, reproducibility |
| Data Scientist | Model performance and validation |
| Operations Team | Process improvements |
| Customers | Outcomes and implications |

Do not communicate every detail to every audience.

Scale technical depth to stakeholder needs.

---

# Selecting the Appropriate Deliverable

Choose the communication format based on the decision being supported.

| Deliverable | Purpose |
|--------------|----------|
| Dashboard | Monitor business performance |
| Executive Summary | Support strategic decisions |
| Analytical Report | Explain evidence and recommendations |
| Technical Documentation | Ensure reproducibility |
| README | Introduce the project |
| Presentation | Explain findings interactively |

Each deliverable serves a different purpose.

Avoid using one deliverable to perform the role of another.

---

# Report Standards

Analytical reports should answer three questions.

## Why was the analysis performed?

Describe:

- business context
- objectives
- analytical questions

---

## What evidence supports the conclusions?

Present:

- data
- methods
- assumptions
- analysis
- validation

---

## What should happen next?

Conclude with:

- findings
- recommendations
- limitations
- future work

---

# Standard Report Structure

```
Introduction

↓

Business Context

↓

Analytical Questions

↓

Data

↓

Methodology

↓

Analysis

↓

Results

↓

Recommendations

↓

Limitations

↓

Conclusion
```

Every section should contribute directly to the business question.

---

# Executive Summary Standard

Decision-makers should understand the project without reading the full report.

A strong executive summary includes:

- Business problem
- Key findings
- Business impact
- Recommendations

Keep technical detail to a minimum.

---

# Dashboard Standards

Dashboards should support decisions rather than display data.

Every dashboard should answer one clearly defined business question.

Examples:

- Which customers require intervention?
- Which products underperform?
- Which regions drive revenue?
- Which loans present elevated risk?

If a dashboard attempts to answer several unrelated questions, split it.

---

# Dashboard Design Principles

Every dashboard should include:

- KPIs
- supporting visualizations
- filters
- clear titles
- concise business commentary

Avoid unnecessary visual complexity.

Decorative elements should never compete with analytical information.

## Chart Selection

Name the relationship before choosing the chart. Most charts show one of nine relationships; pick the chart that shows that relationship most directly.

This applies to every chart, in any tool: EDA plots in Python notebooks, charts in Excel workbooks, Tableau dashboards, and charts in reports, READMEs and posts. Exploratory charts follow the table and rule 1; rules 2 and 3 apply once a chart is kept in a phase document, README, dashboard or post.

| Relationship | Question it answers | Use first | Avoid | Example from my tracks |
|---|---|---|---|---|
| Deviation | How far above or below a reference (target, average, zero)? | Diverging bar | Two side-by-side bars when the gap is the point | Default rate by segment against the portfolio average |
| Correlation | Do two measures move together? | Scatterplot; column + line for an amount and a rate | Reading cause into the pattern | Risk score against default rate |
| Ranking | Which items are highest or lowest? | Bar sorted by value | Unsorted bars; pie charts | Segments ranked by churn rate |
| Distribution | How are values spread, and where are the outliers? | Histogram; box plot to compare groups | Reporting only the average | Loan amounts; days past due |
| Change over time | How did it move over time? | Line; columns for a few periods | Stacked area to compare series | Vintage curves; cohort retention |
| Magnitude | How big compared with the others? | Bar or column from zero | Truncated axes; 3D effects | Disbursements by product |
| Part-to-whole | What share does each part make? | Stacked or 100% bar; waterfall when parts add and subtract | Pies with more than three slices | Portfolio by arrears bucket |
| Spatial | Where is it happening? | Choropleth of rates, not totals | A map when location isn't the point | Default rate by state |
| Flow | How do volumes move between stages or states? | Funnel; waterfall; Sankey for many paths | Sankey for a simple two-step flow | Sign-up funnel; roll rates between arrears buckets |

Rules:

1. One relationship per chart. If a chart needs two, split it.
2. The title states the finding, not the measure: "Defaults doubled after June", not "Default trend".
3. Show the same relationship with the same chart type throughout a project.

Every kept chart (an image saved to `outputs/` or `reports/`, or a Tableau worksheet) has a row in `docs/charts.md`: file, relationship, chart type, title and, when the chart type is not one listed above, the reason. `tools/check_charts.py` checks the register against the charts on disk, and the chart code for 3D charts and bar charts that do not start at zero. It cannot judge whether the relationship named is the right one for the question; that stays a review by eye.

The nine relationships come from the [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) by the FT Visual Journalism Team (poster licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). The table is written for this playbook; the poster has more chart types for each relationship.

## Chart Integrity

- Bar charts start at zero. A line chart may start elsewhere, with the axis labelled.
- Axes are automatic unless a fixed range is needed; a fixed range is stated in the chart or its caption.
- Every KPI and chart uses the filters its title describes. A KPI on a page filtered to a Top N reports the Top N only, and says so.
- Text boxes contain no typed figures. Figures in dashboard text come from calculated fields.
- Colours are checked for contrast and colour blindness; red is reserved for severity.
- A title states only what the marks support. A finding does not rest on a segment flagged as under the minimum segment size; that segment is left out of the claim (and out of the chart, with a note, if its interval would set the scale).
- Panels with their own y-scales say so in the subtitle, so a reader does not compare bar heights across them.
- An interval whisker is visible against every mark it crosses (`docs/house_style.md` → Chart Treatment).

---

# Storytelling Framework

Every analytical presentation should tell a coherent story.

Recommended structure:

```
Situation

↓

Problem

↓

Evidence

↓

Insight

↓

Recommendation

↓

Expected Business Impact
```

This is the order for building the argument. A presentation gives the
answer first and then the evidence (Presentation Standards).

Avoid presenting disconnected charts.

Every visualization should advance the narrative.

---

# Presentation Standards

A project that will be featured on the portfolio site or discussed in
interviews gets a presentation deck. For any other project, tick the
presentation boxes as not applicable, with the reason.

Slides exist to support the presenter—not replace them.

### Storyline first

Agree the storyline in `docs/presentation_notes.md` before building
any slide:

- the audience, and what they care about,
- the decision they are asked for,
- the time available,
- the title of every slide.

Read down the titles alone. If they do not tell the whole story, change
them before drawing anything.

### Shape of the deck

About ten slides for ten minutes, then a "Backup" divider and four
backup slides for the questions most likely to be asked.

| Slide | Holds |
|-------|-------|
| 1 | The question the audience has to answer |
| 2 | The answer and the decision asked for |
| 3 | Why the question matters, or why it is hard |
| 4–8 | The evidence, starting with why the result can be trusted |
| 9 | What the data cannot show |
| 10 | The decision again, with the next steps |
| 11 | "Backup" |
| 12–15 | One answer to a likely question each |

- The answer comes on slide 2, so an audience that stops early still has it.
- Every title states a finding ("Default rises with every tier, from
  2.23% to 47.11%"), not a topic ("Results by tier").
- One slide communicates one primary idea.
- Limits get their own slide. A limit said only aloud is lost to anyone
  who reads the PDF.

### Figures and charts

- Charts are native PowerPoint charts drawn from the saved outputs, in
  the house palette. A notebook image cannot be corrected or read well
  at slide size.
- Check every figure on the slides and in the notes against the outputs.
  `check_figures.py` does not read PowerPoint files.
- Every slide's notes end with "Sources:" and the output files used. A
  figure the project does not print is labelled "Derived:", with its
  arithmetic.
- Follow the dataset's terms: no loan-level, borrower-level or
  customer-level records.

### Publish the PDF, keep the PowerPoint

The speaker notes hold prepared answers, so the PowerPoint file stays
in the private knowledge repository. The project gets the PDF only:
`docs/<topic>_slides.pdf`, exported without notes, listed in
`docs/documentation_index.md` and linked from the README and the
project page.

Before merging the PDF, compare it with the deck and look at every page:

```bash
python3 ~/analytics-playbook/tools/check_deck.py <deck>.pptx docs/<topic>_slides.pdf
```

The export can cut off a label that looks right in PowerPoint. After any
edit to the deck, export the PDF again and repeat the check. Then
rehearse once aloud, with a timer.

---

# Slide Design Principles

Prefer:

- simple layouts,
- large readable fonts,
- high contrast,
- limited colour palette,
- one or two charts per slide.

Avoid:

- paragraphs,
- clutter,
- decorative graphics,
- excessive animation.

Every visual element should support understanding.

---

# Writing Standards

Analytical writing should be:

- precise,
- concise,
- evidence-based,
- logically structured.

Avoid:

- vague pronouns,
- unsupported claims,
- unnecessary jargon,
- filler phrases,
- overly complex sentences.

Every sentence should contribute information.

---

# Recommendation Standard

Recommendations should always answer:

1. What should be done?
2. Why?
3. What evidence supports it?
4. What business value is expected?
5. What risks or assumptions remain?

Recommendations should be practical rather than theoretical.

---

# Communicating Uncertainty

Professional analysts communicate uncertainty explicitly.

Instead of writing:

> The model will identify future churn.

Write:

> The model estimates the probability of customer churn based on historical patterns and should be interpreted alongside business judgment.

Honest communication builds trust.

---

# Communication Checklist

Before publishing any deliverable, confirm:

- □ Business objective is clear.
- □ Audience is correctly identified.
- □ Evidence supports every claim.
- □ Visualizations answer a business question.
- □ Recommendations are actionable.
- □ Limitations are documented.
- □ Technical language matches audience knowledge.
- □ Conclusions reflect the strength of the evidence.

---

# Part V — Operational Standards

Professional analytics depends on more than sound methodology.

Projects must also be reproducible, maintainable, secure, and easy for others to understand.

This section defines the operational standards that govern how analytical work is organised, documented, reviewed, and published.

---

# Repository Standards

## Public and Private Content

A public repository is read by recruiters, hiring managers and clients, often for a minute or two. Every file in it is written for that reader. Before a repository goes public, decide for each kind of content where it belongs:

| Content | Where it lives | Why |
|---------|----------------|-----|
| Findings, charter, phase records, Methods Explained, Corrections | Project repository | The evidence and reasoning a reviewer checks |
| Published Surfaces list | `docs/published_surfaces.md` | Bookkeeping; kept out of the README so it ends on findings |
| Learning notes and interview preparation | Private analyst-knowledge-base repository, `08-learning-notes/<project>.md` | Study material, not professional output |
| Raw data, credentials, local paths | Nowhere in the repository | Licensing, security and privacy |

`tools/check_publication.py` checks a project before it goes public: leftover template comments and placeholders, absolute local paths in any tracked text file, private notes committed by mistake, references to the private repository, and scaffolding from `new_project.py` that was never used or filled in (template text in `.sql` files, `.gitkeep` files, a `.figures-allow` with no figures, template placeholder values in `.env.example`). It runs at the end of Phase 5, not as a commit hook, because comments and placeholders are expected while the work is in progress.

Every new template section is given a reader before it is added: if the section is for the author rather than the reader of the findings, it goes in the private repository.

## Directory Structure

Every project should follow a consistent directory structure.

```
project/

├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── notebooks/
│
├── outputs/
│
├── sql/
│
├── tableau/
│
├── assets/
│
├── reports/
│
├── tools/              (check tools, sync_main.py and profile_data.py, copied from the playbook)
│
├── .github/            (pull request template, and the checks GitHub runs after each push)
│
├── README.md
│
├── PROJECT_INFO.md
│
├── LICENSE
│
├── .gitignore
│
├── .env.example        (only while the project reads settings from .env)
│
├── .figures-allow      (only when a hand-checked figure is listed)
│
├── .pre-commit-config.yaml
│
└── requirements.txt
```

Projects should remain organised from the first commit to the final publication.

New projects are created with `tools/new_project.py` in the playbook repository. It builds this structure from the templates in `templates/`, so the playbook, the templates and the tool are versioned together. Run it with `--dry-run` first.

---

# Documentation Standards

Documentation should evolve throughout the project rather than being reconstructed at the end.

Every project should include:

```
README.md

docs/

documentation_index.md

data_dictionary.md

project_glossary.md

assumption_register.md

cleaning_log.md

tableau_blueprint.md

house_style.md

charts.md

security_notes.md

phase_00_setup.md

phase_01_data_preparation.md

phase_02_business_analysis.md

phase_03_method_selection.md

phase_04_advanced_analysis.md

phase_05_reporting.md

executive_summary.md

presentation_notes.md

published_surfaces.md
```

Documentation should explain both **what** was done and **why** it was done.

## Reasoning in the Project Files

The reasons for a project's decisions are kept in the project files, not only in the conversation or notes where they were worked out. Someone rereading the repository, the author included, should be able to follow every decision without the chat.

- **Methods Explained**, in each phase document: a decision record for a reviewer. For every method, rule or definition used in the phase: the decision and its settings, the alternatives considered and why they were not used, and how to read the result. Stated once and plainly; background on how a method works belongs in analyst-knowledge-base, not in the project.
- **Reasons beside rules:** every Decision Rule or Analysis Rule in `PROJECT_INFO.md` carries its reason.
- **Learning notes** are private and kept outside the project (see Public and Private Content).
- Notebooks follow the Notebook Header and Code Comment Standards.

## Single Source of Truth

Each fact or decision is recorded in one authoritative document. Other documents link to it instead of repeating it, so copies cannot drift apart.

| Content | Authoritative document |
|---------|------------------------|
| Business question, hypotheses, metrics, decision rules, scope, risks | `PROJECT_INFO.md` |
| Assumptions and their validation status | `docs/assumption_register.md` |
| Variables, types and valid values | `docs/data_dictionary.md` |
| Data quality issues and cleaning decisions | `docs/cleaning_log.md` |
| Terms and definitions | `docs/project_glossary.md` |
| What happened in a phase: work done, issues, results | `docs/phase_NN_*.md` |
| How to reproduce the project | `README.md` |

Phase documents record what happened during the phase and link to the charter for the decisions themselves. `PROJECT_INFO.md` → Initial Assumptions is a Phase 0 snapshot; the assumption register is the version kept up to date.

### Figures in Text

Every figure quoted in a README, phase document, page, dashboard text or SQL comment comes from an output that computed it. In notebooks, write findings as f-strings that read from the result, never as typed numbers. When a result changes, re-run and copy the new figure; do not edit a number by hand.

Round a figure once, where it is printed or written. Rounding a value that was already rounded can give the wrong last digit: 0.605499 is 0.605, but saved as 0.6055 and rounded again it becomes 0.606. So result tables are saved unrounded, with no `ROUND` in the SQL and no `.round()` before saving, and a figure is taken from the saved table, not from a rounded printout. `save_table` in the notebook templates writes 12 significant digits: enough for any figure, and the same on every run, where the last digits of a full-precision sum can change.

A figure that does not come from the project's data (an industry benchmark, a market rate, a published average) needs a source linked beside it. A benchmark without a source is removed, however familiar it sounds.

Check figures with `tools/check_figures.py`. A derived figure checked by hand (a sum, ratio or annualised value) is listed in the project's `.figures-allow` file with the calculation beside it, so the next check passes and the reason is on record.

When a fact changes, update the authoritative document and check the documents that link to it.

### Published Surfaces

Findings are repeated outside the repository: the project page, the portfolio site card, the GitHub profile README, the resume, LinkedIn posts and dashboard text. Single source of truth cannot reach these, so they are listed instead.

`docs/published_surfaces.md` lists each place the findings appear, its link, the figures it quotes, and the date it was last checked. The figures column shows which surfaces a changed figure affects. It is kept out of the README, which is written for the reader of the findings. When a figure changes, every surface in the table is updated in the same piece of work, and the dates are refreshed. It is first filled in after the Phase 5 merge, once the repository is public, under the phase document's After the Merge checklist.

Two commands, run from the playbook repository, check the figures outside the projects. Both read the projects as published on GitHub.

- `python3 tools/check_published.py surfaces` compares the list with the portfolio site card and the profile README: figures listed but missing from the page, on the page but not listed, or in none of the project's documents. Run it after editing the site, the profile README or a surfaces file.
- `python3 tools/check_published.py posts <content folder>` checks every figure on a carousel or a calendar post against its project. Run it before scheduling posts and after correcting a project's figure. A correct figure that no document holds goes in the content folder's `.figures-allow`, with its calculation.

The resume, dashboards and posts already online are still checked by eye.

---

# Data Dictionary Standard

The data dictionary should be created during Phase 1 and updated whenever new variables are introduced.

Each variable should include:

- Name
- Data type
- Business meaning
- Valid values (where applicable)
- Units or currency, as recorded in the source (do not convert a currency without stating the rate and date)
- Missingness
- Cleaning decisions (with a pointer to the cleaning log entry)

Engineered variables should additionally document:

- Business objective
- Creation logic
- Assumptions
- Interpretation
- Limitations

---

# Assumption Register

Every analytical assumption should be recorded explicitly.

Each assumption should include:

| Field | Description |
|-------|-------------|
| Assumption | Statement being assumed |
| Category | Business / Data / Analytical / Technical |
| Reason | Why the assumption was necessary |
| Potential Impact | How results may change if the assumption is incorrect |
| Validation Status | One of the statuses below, with the date and evidence |

Validation statuses:

| Status | Meaning |
|--------|---------|
| Untested | Not yet evaluated |
| Partially Validated | Some supporting evidence exists, but uncertainty remains |
| Validated | Evidence supports the assumption within the scope of the project |
| Rejected | Evidence shows the assumption was incorrect |
| No Longer Applicable | No longer relevant after a change in scope or method |
| Not testable | A pre-specified decision, a framing choice, or a claim the available data cannot confirm or reject. Recorded for transparency, with the reason |

A status changes only after the check has been carried out. "Not testable" is not a weaker form of "Untested": it records that no check is possible, so the limitation must be carried into the findings.

Assumptions that would change the conclusion if wrong are listed separately as high-risk, each with a mitigation plan.

Separating assumptions from observations improves transparency and helps reviewers assess analytical risk.

---

# SQL Standards

SQL scripts should be modular, readable, and reproducible.

Recommended naming convention:

```
00_setup.sql

01_data_preparation.sql

02_business_analysis.sql

04_modelling.sql
```

The number is the phase (File Naming Standards).

Each SQL script should begin with:

- Project
- Phase
- Purpose
- Author
- Last Updated
- Status

Comment SQL by the same standard as Python code (see Code Comment Standard below).

Where appropriate, use:

- indexes
- views
- stored procedures
- transactions
- execution plans
- query optimisation

Optimise queries only after correctness has been established.

## SQL in Steps

A SQL file is divided into numbered steps, each opened by a comment line that names it:

```
-- @step 4: date check
```

- A step builds one table, or checks one, so a problem is found at the step that caused it. The block under the line says why the step exists and what one row is.
- Steps are numbered 1, 2, 3 and so on, in the order they run.
- The line is an ordinary SQL comment, so the file still runs whole in any engine.
- A notebook runs one step per cell with `run_step(n)`, then checks its result in the same cell or the next. `run_step` prints the step's title, so a reader sees what the cell did without opening the SQL file.
- `new_project.py --sql-engine duckdb` puts the code for this in the loading notebook. A later notebook copies that cell and changes `SQL_PATH`, so every notebook uses the same version. `templates/notebooks/analysis_template.ipynb` marks the place.
- Dates are checked while they are still text: `check_dates_sql` in the database, or `check_dates` on a table loaded into pandas. Both apply the same rules.

---

# Python Standards

Each notebook should represent one major analytical phase.

Recommended structure:

```
Introduction

↓

Imports

↓

Configuration

↓

Data Loading

↓

Analysis

↓

Validation

↓

Outputs
```

General principles:

- Explain reasoning with Markdown before code.
- Use descriptive variable names.
- Keep notebooks reproducible.
- Avoid hidden state.
- Load secrets from `.env`.
- Never overwrite raw data.
- Where a step is random (sampling, bootstrap, train/test splits, model fitting), set a seed in the configuration cell (`RANDOM_SEED = 42`), so a re-run gives the same result. A notebook with no random step has no seed.
- Start each notebook from `templates/notebooks/notebook_template.ipynb`. The Checksum (or Warehouse Snapshot) and Date Check cells belong in the loading notebook; delete them from later notebooks. Keep `check_rows` wherever tables are joined or filtered.
- Published notebooks carry no instructions to the author and no playbook citations; those belong here.
- Build paths from the project root. No absolute local paths (`/Users/...`) and no debug cells such as `os.getcwd()` in a published notebook.

Code should communicate intent as clearly as results.

## Notebook Header Standard

Every notebook opens with one Markdown cell:

```markdown
# [Project Title]

## [Project Subtitle]

**Notebook:** NN_name.ipynb  
**Phase:** N — [Phase name]  
**Source:** [Dataset name, file, row count and original publisher]  
**Author:** [Name]  
**Date:** YYYY-MM-DD  

## [Notebook purpose as a heading]

[One paragraph: what this notebook does, what it reads and what it produces.]
```

The header lets a reader identify the notebook, its phase and its data without running it. Keep step numbers from external workflow documents out of the header, since those documents are not part of the repository.

## Code Comment Standard

Comments explain **why** a step is done and what non-obvious calls do. They do not repeat what the code already says.

- Comment each import with what it is used for.
- Comment settings and constants with where the value comes from (for example, how an expected row count was confirmed).
- Explain parameters whose effect is not obvious from their name (for example, a load job's write disposition).
- Explain each check: what it tests and what a failure would mean.
- In SQL, give each query a numbered heading comment stating the question it answers.
- Where a tool or service is used for the first time in a project, explain the concept briefly, so a reader new to it can follow.

A reader who has not seen the project should be able to follow the code from the comments and Markdown alone.

---

# Dashboard Build Standards

Design standards are in Part IV → Dashboard Standards, Dashboard Design Principles, Chart Selection and Chart Integrity. When building:

- Plan the dashboard in `docs/tableau_blueprint.md` before building it, then write the step-by-step build guide from `templates/docs/tableau_build_guide_template.md`. The guide is instructions for the builder, kept with the project's working files as a Word document, not in the repository; its rules and recipes stay as written.
- Name sheets `NN - Type - Name`, numbered KPIs first, then charts, then tables, then text sheets, so every chart is numbered before any table.
- Lay the dashboard out in tiled containers, each renamed: `VC - Main`, holding one `HC - <Row>` per row with a fixed height, and sheets with fixed widths. A panel is the object itself (navy background, inner padding 12), not a blank behind text. Floating objects are for true overlays only, each recorded with its reason. Floating positions typed as x and y drift out of line and stack in the wrong order when an object is resized.
- A FIXED level-of-detail field on a view is used as MIN (or ATTR), never SUM, because its value repeats on every row. KPI and text sheets have tooltips off.
- Follow the house style in `docs/house_style.md`, which `new_project.py` copies into every project: navy and gold palette, one font family, a fixed 1366 × 768 canvas (1600 × 900 scrolls on a 13-inch laptop), KPI cards, insight and recommendation panels, chart treatment and tooltip settings. A project that needs a different value records it, with the reason, under the house style's Departures.
- Tooltips: Show tooltips on (Responsive), Include command buttons off, Allow selection by category off. Keep Only and Exclude let a viewer change what the dashboard shows, so its titles would no longer match the marks.
- Add navigation where there is more than one dashboard.
- Once the packaged workbook is saved, run `python3 tools/check_twbx.py` (also run by `check_phase.py 5`).
- After publishing, check the dashboard on Tableau Public, not only in Desktop: Public draws fonts slightly larger, so a text box that fits in Desktop can show `#####` online.
- Save the packaged workbook (`.twbx`) in `tableau/`. Export the whole dashboard as an image to `assets/dashboard_preview.png` and show it in the README as a preview that links to the live dashboard. It is not a kept chart, so it needs no row in `docs/charts.md`.
- Draw the README's finding charts in code, not as dashboard screenshots: copy `templates/notebooks/report_charts_template.ipynb` to `notebooks/05_report_charts.ipynb`. It reads the result tables in `outputs/` and the colours in `docs/house_style.md`, states each finding in the title with the figure read from the table, stops if a title's finding no longer holds, and saves `outputs/chart_NN_<name>.png`, each with a row in `docs/charts.md`. A chart drawn this way re-runs with the data and is checked by `check_charts.py`; a screenshot is neither. After the last chart: add a row for each chart to `docs/charts.md` (file, relationship, chart type, title), use the charts in the README's Key Findings with the executive summary's wording, and run `python3 tools/check_charts.py`.

---

# File Naming Standards

Lower case, with underscores between words. A number at the front sorts files in the order they are read.

| File | Name | Example |
|------|------|---------|
| SQL | The phase number, then what it does. A phase without SQL has no file, so a number can be missing | `02_business_analysis.sql`, `04_modelling.sql` |
| Notebooks | Numbered in run order, so one phase can span two and the number is not the phase | `01_data_loading.ipynb`, `02_cleaning_eda.ipynb` |
| Result tables | `pN_<name>.csv` in `outputs/`, N being the phase that made it. `save_table` in the notebook templates checks this | `p2_default_by_vintage.csv` |
| Kept charts | `chart_NN_<name>.png` in `outputs/`, numbered in the order the README shows them. `.gitignore` commits no other image from `outputs/` | `chart_01_funnel.png` |
| Processed data | What the table holds, then its state. Not committed | `customers_clean.csv` |

Consistent naming improves collaboration and reproducibility.

---

# Version Control Standards

Version control should document analytical progress rather than simply storing files.

Recommended commit style:

```
feat:

fix:

docs:

refactor:

test:
```

Examples:

```
feat: build customer segmentation logic

docs: update cleaning log

fix: correct missing value treatment

refactor: optimise SQL joins
```

## Branching Strategy

Work on new phases, features, or extensions should happen on a
dedicated branch — never directly on `main`.

This keeps `main` permanently in a clean, portfolio-ready state,
regardless of whether the repository is public or private.
Repository visibility controls who can see the repo; it does not
clean up commit history. Branching does.

Standard flow:

1. Create a feature branch before starting new work:
   `git checkout -b phase-N-description`
2. Commit normally while working on the branch.
3. Push the branch: `git push -u origin phase-N-description`
4. Open a Pull Request to merge into `main` once the work is
   complete and reviewed. New projects include `.github/pull_request_template.md`,
   so every pull request opens with the phase exit checks.
5. Squash commits during merge where useful, so `main` reflects
   one clean, descriptive commit per completed unit of work.
6. Delete the branch on GitHub, then run `python3 tools/sync_main.py`.
   It updates `main` and deletes the local branches whose changes are
   in it. `git branch --merged` does not find squash-merged branches,
   because their own commits are not on `main`.

A hook refuses a commit made directly on `main` (`tools/protect_main.py`,
Automated Checks), so a skipped step 1 is caught before anything is
committed.

Recommended branch naming:

```
phase-7-inference-prediction
fix-tableau-color-mapping
docs-update-data-dictionary
```

`main` should always represent the current, complete, working
state of the project.

Commit messages should explain **why** the change was made.

---

# Reproducibility Standard

Another analyst should be able to reproduce the project using only:

- repository contents,
- documentation,
- raw data,
- dependency list,
- and project instructions.

Projects requiring undocumented manual steps are not considered reproducible.

Before publication:

- Pin exact package versions in `requirements.txt` (`pip freeze`, trimmed to the packages the project imports).
- Restart the kernel and run every notebook from top to bottom; the published outputs are the ones from that run.
- Re-run SQL from the raw layer and confirm the row counts match the phase documents.

---

# Security Standards

Never commit:

- passwords
- API keys
- database credentials
- access tokens
- confidential client data

Use:

- `.gitignore`, including credential file patterns (`*.pem`, `*.key`, service account JSON files)
- `.env` for local settings, with a committed `.env.example` that lists the variable names only (both removed when the project reads no settings)
- the `detect-secrets` pre-commit hook, which stops tokens and password-like values before they are committed (Automated Checks)
- the platform's own login (for example, application default credentials) instead of key files in the project folder
- anonymised datasets
- secure credential storage

### Client Work

- Get the client's written permission before using any part of a client project in a portfolio, and agree what can be shown.
- Client data, client names and deliverables stay out of public repositories unless the client agrees. Describe the work in general terms ("an independent client") instead.
- Keep client files in a private location, and delete or return them when the engagement ends if the agreement says so.

Security is part of analytical professionalism.

---

# Quality Assurance

Before publication, verify:

## Analysis

- □ Business question answered
- □ Appropriate analytical method selected
- □ Assumptions documented
- □ Evidence supports conclusions
- □ Validation completed

---

## Code

- □ SQL executes without errors
- □ Notebooks run from top to bottom after a kernel restart
- □ Random seeds set; package versions pinned
- □ No hidden dependencies
- □ No temporary code, debug cells or absolute local paths remain
- □ `python3 tools/check_phase.py 5` passes (pre-commit hooks, notebooks from a fresh kernel, charts, figures, the Tableau workbook and the publication check)

---

## Documentation

- □ README updated
- □ Data dictionary complete
- □ Cleaning log complete
- □ Assumption register complete
- □ Documentation index updated

---

## Figures

- □ `tools/check_figures.py` passes: every number on the page and README found in the repository outputs or listed in `.figures-allow`
- □ Dashboard text contains no typed figures: every figure comes from a field (Chart Integrity)
- □ No figure is typed next to the code that computes it
- □ Every external figure has a linked source
- □ Every surface in `docs/published_surfaces.md` checked and dated

---

## Dashboard

- □ KPIs verified
- □ Visuals consistent with analysis
- □ Filters functioning
- □ Business commentary accurate
- □ Chart Integrity checks passed (zero baselines, axes, filter scope)
- □ Chart types match the relationships shown (Chart Selection)

---

## Repository

- □ Folder structure organised
- □ Credentials removed
- □ `.gitignore` verified
- □ Outputs exported
- □ Final datasets saved

---

# Automated Checks

Checks that a computer can make run on every commit, so a slip is caught before it reaches `main`. `new_project.py` sets them up in every new project: it copies `check_figures.py`, `check_notebooks.py`, `check_publication.py`, `check_phase.py`, `check_charts.py`, `check_twbx.py`, `sync_main.py` and `profile_data.py` into the project's `tools/` and writes `.pre-commit-config.yaml`.

| Check | Runs | Catches |
|-------|------|---------|
| Large files (5 MB) | Every commit | Raw data committed by accident |
| Private keys | Every commit | Keys, including the one inside a cloud service-account JSON file |
| Secrets (`detect-secrets`) | Every commit | API tokens in known formats (GitHub, AWS, Slack, Stripe and others) and values assigned to names such as `password`, `secret` or `api_key`, in code, notebooks and config files. Its random-string detectors are off, because they flag notebook images and checksums. A line that is not a secret ends with `# pragma: allowlist secret` |
| Merge markers | Every commit | Unresolved `<<<<<<<` conflicts |
| `check_notebooks.py` | Commits that change a notebook | Empty cells, cells never run or run out of order, saved errors, absolute local paths, outputs that change on every run (an object's memory address) |
| `check_figures.py` | Commits that change `README.md` or `docs/` | Figures in the write-up that no output holds, and figures that may have been rounded twice (Figures in Text). Also lists causal and predictive wording for review against Principle 4, as a warning that never blocks. `--text` also checks a draft outside the project, such as a post |
| `check_charts.py` | Commits that change a notebook, a `.py` file, `docs/charts.md` or a chart in `outputs/`, `reports/` or `tableau/` | A kept chart missing from `docs/charts.md`, a relationship that is not one of the nine, a chart type not listed for its relationship without a reason, 3D charts, bar charts that do not start at zero. Warns on pie charts and titles that name a measure instead of a finding (Chart Selection) |
| `check_twbx.py` | By hand, at the end of Phase 5, once the packaged workbook is saved | Sheet names out of the KPI → Chart → Table → Text order, FIXED fields used as SUM, tooltips on KPI and text sheets, typed figures in dashboard text and titles, millions formats with no decimal, dual-axis tooltips that show the axis field (Dashboard Build Standards) |
| `protect_main.py` hook | Every commit | A commit made directly on `main`. Nothing is committed and the changes stay in place |
| `sync_main.py --check` | Every push | Local `main` behind GitHub. A warning only; it never stops the push |
| GitHub Actions (`.github/workflows/checks.yml`) | Every push, on GitHub | The commit hooks on every file and the figures in the phase documents; once the repository is public, also `check_twbx.py` and `check_publication.py`. Catches a commit made with `--no-verify` or from a computer without the hooks |
| `check_publication.py` | By hand, at the end of Phase 5, before the repository goes public | Template comments and placeholders, absolute local paths, private notes, references to the private knowledge base, unused scaffolding, an `.env.example` with no settings, unpinned packages, author notes (playbook citations and template instructions in notebooks and Markdown, playbook references in config files), boxes left unticked in published documents, and documentation-index rows not Complete or dated before the file's last change (Public and Private Content) |
| `check_published.py` | By hand, from the playbook repository, after a published page, post or figure changes | Figures on the portfolio site card, the profile README, carousels and calendar posts that the project does not hold, or that its published-surfaces list misses (Published Surfaces) |
| `check_deck.py` | By hand, from the playbook repository, before a deck's PDF is merged | Words on a slide or chart missing from the PDF, a page count that differs, speaker notes in the PDF, slides without notes or sources, pictures where a native chart belongs, notes too long for the time (Presentation Standards) |
| `check_notebooks.py --execute` | By hand, at the end of each phase | A notebook that fails when run top to bottom from a fresh kernel |
| `check_phase.py N` | By hand, at the end of phase N, before its pull request | Runs the checks due at that phase in one go: pre-commit hooks on every file, then (Phases 1–5) notebooks from a fresh kernel, the figures in the phase documents written so far and the chart check, then (Phase 5) figures in text, the Tableau workbook and the publication check. Also lists unticked Exit Checklist boxes |

Rules:

- Install the hooks once per clone: `pip install pre-commit && pre-commit install` (commit and push hooks together). The first run downloads the hook code once and reuses it after that.
- The hook on `main` is separate, so it also covers repositories without `pre-commit`, such as the portfolio site. `new_project.py` adds it to a new project. For any other clone, run `python3 ~/analytics-playbook/tools/protect_main.py` once inside it: hooks live in `.git` and are never pushed.
- A failed hook means the commit did not happen. Fix the cause and commit again.
- After a push, GitHub shows a green tick or a red cross beside the commit and its pull request. Look at it before merging; a red cross does not block the merge. The notebooks are not run there, because the raw data is not in the repository: `check_phase.py` runs them on your computer.
- `git commit --no-verify` skips the hooks. Use it only when a check is wrong for a good reason, and say why in the pull request.
- Notebook outputs are kept, not stripped: they are the evidence `check_figures.py` reads.
- A project keeps the copies of the tools it was created with. To use a newer version, copy the file from the playbook repository in its own pull request.
- The checks do not judge meaning. A correct number attached to the wrong group still passes, so the meaning of every claim is still reviewed by eye (Principle 9).

---

# Corrections and Withdrawals

Published work is corrected openly, not silently.

**Correct** when a figure or claim is wrong but the analysis still answers its question:

1. Fix the figure at its source (the notebook or query), re-run, and update the authoritative document.
2. Add a dated **Corrections** note to the README: what changed, the old and new values, and why.
3. Update every surface in `docs/published_surfaces.md`.

**Withdraw** when the error undermines the analysis itself (for example, a date import error that removed most of the rows):

1. Replace the README's opening with a dated correction notice that states the error, its effect and that the findings should not be used.
2. Mark the project as withdrawn on the project page, and remove it from the portfolio site, the profile README and the resume.
3. Keep the repository public with the notice, so the history stays honest, unless the data licence requires otherwise.
4. If the question is still worth answering, rebuild it as a new project rather than patching the old one.

Record each correction or withdrawal in the phase document where the error was made, and add the lesson to this playbook if a standard would have caught it.

---

# Standard Deliverables

Every completed analytics project should include, where appropriate:

- README
- SQL scripts
- Python notebooks
- Raw data access: source link, licence, checksum and download steps (raw files are not committed)
- Processed datasets, where the licence allows
- Dashboard
- Dashboard preview image in `assets/`, linked to the live dashboard
- Report charts drawn in code (`outputs/chart_*.png`)
- Executive summary
- Data dictionary
- Assumption register
- Cleaning log
- Project glossary
- Technical documentation
- Presentation materials

Deliverables should reflect the needs of the intended audience.

---

# Portfolio-to-Workplace Mapping

| Portfolio | Workplace Equivalent |
|------------|----------------------|
| README | Executive Summary |
| Repository | Project Workspace |
| Notebook | Analytical Workbook |
| Dashboard | BI Report |
| Documentation | Technical Documentation |
| Business Questions | Stakeholder Requirements |
| Deliverables | Sprint Deliverables |
| Findings | Business Recommendations |

The terminology changes.

The analytical process does not.

---

# Lessons Learned

Across projects, several recurring lessons have emerged.

- Data quality issues often reveal business problems.
- Missing values may contain valuable information.
- Outliers deserve investigation before removal.
- Simple methods often answer business questions more effectively than complex ones.
- Documentation is as important as analysis.
- Reproducibility builds trust.
- Validation should precede interpretation.
- Communication determines whether analytical work creates business value.

These lessons should influence future projects unless new evidence suggests otherwise.

---

# Continuous Improvement

This playbook is a living document.

Whenever a project introduces:

- a better analytical method,
- a stronger documentation practice,
- an improved workflow,
- a reusable validation procedure,
- or a clearer communication technique,

the playbook should be updated and the change recorded in the Version History.

A version change updates the templates in `templates/` and `PLAYBOOK_VERSION` in `tools/new_project.py` in the same pull request. A rule that exists only in the playbook text is skipped when the phase documents are filled in. Every release also updates the header's Current Version and Last Updated, makes only the new Version History row bold, and updates the Quick Start's Word copy (its footer carries the version). `python3 tools/check_release.py` checks these, and that every tool and template is listed and used, before the pull request.

After a release is merged, update the playbook card on the portfolio site: the version, the number of check tools and the number of modules, and the count in the profile README if it changed. For several releases in a row, one update after the last is enough. `python3 tools/check_published.py surfaces` reports a card that is behind.

Continuous improvement should be intentional rather than reactive.

The objective is not to build a perfect process.

The objective is to build a better process with every project.

---

# Final Principle

Professional analytics is not defined by the complexity of its models.

It is defined by the consistency of its thinking.

A professional analyst:

- understands the business problem,
- selects an appropriate method,
- documents assumptions,
- validates results,
- communicates honestly,
- and supports better decisions.

That standard—not any individual tool, programming language, or statistical technique—is the foundation of this playbook.
