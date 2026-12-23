# Data Analysis Playbook
### A Personal Standard Operating Procedure for End-to-End Analytics Projects

> A practical, project-tested framework for planning, executing, validating, documenting, and communicating analytics projects—from business problem to business recommendation.

**Author:** Taofeek Salami

---

## Overview

Most analytics resources teach individual tools.

This repository focuses on something different:

> **How professional analytical work is performed.**

The **Data Analysis Playbook** captures the workflow, standards, and decision-making framework I developed across multiple end-to-end analytics projects.

Rather than documenting a single project, it serves as a reusable operating manual for approaching analytics work consistently, transparently, and reproducibly.

Although the examples come from portfolio projects, the workflow is designed to scale naturally to professional analytics environments.

---

# Philosophy

Professional analytics is not defined by the complexity of its models.

It is defined by the consistency of its thinking.

Every project should:

- Start with a clearly defined business problem.
- Select methods appropriate to the question.
- Preserve analytical evidence.
- Document assumptions.
- Validate findings.
- Communicate conclusions honestly.
- Support better business decisions.

The objective is not impressive analysis.

The objective is **trustworthy analysis**.

---

# What You'll Find

## 📘 Data Analysis Playbook

The core handbook covering the complete analytics lifecycle, including:

- Business problem framing
- Project planning
- Data preparation
- Exploratory analysis
- Business analysis
- Analytical method selection
- Statistical analysis
- Predictive modelling
- Reporting
- Dashboard design
- Executive communication
- Documentation
- Quality assurance
- Repository standards
- Continuous improvement

---

## 📂 Templates

Reusable templates for future analytics projects.

Examples include:

- README and project charter (PROJECT_INFO) templates
- Phase documentation templates
- Data dictionary, glossary, assumption register and cleaning log templates
- SQL header template
- Notebook template with the standard header
- Tableau blueprint, house style and build-guide templates
- Analysis notebook template, with plausibility checks
- Report-charts notebook template
- Chart register and published-surfaces templates
- `.gitignore`, `.env.example`, the pre-commit configuration and the GitHub Actions workflow

The objective is to eliminate repetitive setup work while maintaining consistent project quality.

---

## 🚀 Using the Playbook

**Start with [`guide/QUICKSTART.md`](guide/QUICKSTART.md)** ([Word copy](guide/Playbook_Quick_Start.docx)): one-time setup, starting a project, the loop for each phase, and which check to run when and from which folder.

In short:

```bash
# From ~/analytics-playbook: create a project
python3 tools/new_project.py --dry-run --title "Project Title" --domain "Domain" --data ~/datasets/<source>
python3 tools/new_project.py --title "Project Title" --domain "Domain" --data ~/datasets/<source>

# From the project folder: at the end of each phase N (0 to 5)
python3 tools/check_phase.py N
```

| Tool | What it does |
|---|---|
| `new_project.py` | Builds a project from the templates: folders, documents, notebook and SQL stubs, check tools, pre-commit hooks, the GitHub repository and a `phase-0-scoping` branch; `--module` adds a Project-Type Module's items to the phase Exit Checklists; `--sql-engine duckdb` adds DuckDB and the notebook code that runs SQL step by step |
| `check_phase.py` | Runs every check due at the end of a phase, including the figures in the phase documents, and lists unticked Exit Checklist boxes |
| `check_notebooks.py` | Notebook problems: empty cells, cells out of order, saved errors, local paths, outputs that change on every run; with `--execute`, a run from a fresh kernel |
| `check_figures.py` | Figures in the README and pages that no output holds, or that may have been rounded twice; causal and predictive wording listed for review |
| `check_publication.py` | Template text, author notes, open boxes, stale documentation-index dates, local paths, private notes and references, unused scaffolding and unpinned packages left before the repository goes public |
| `check_charts.py` | Kept charts missing from the chart register `docs/charts.md`, chart types that do not match their relationship (Chart Selection), 3D charts and bar charts that do not start at zero |
| `check_twbx.py` | The saved Tableau workbook against the dashboard standards: sheet order, FIXED fields used as SUM, tooltips on KPI and text sheets, typed figures, millions formats, dual-axis tooltips |
| `sync_main.py` | After a pull request is merged: updates `main` and deletes the local branches whose changes are in it, squash merges included; `--check` only warns when `main` is behind |
| `protect_main.py` | Stays in this repository: adds a Git hook that refuses a commit made directly on `main`, to one repository or, with `--all`, to every repository of yours. `new_project.py` adds it to new projects |
| `profile_data.py` | Profiles a table before cleaning (DuckDB): type, blanks, distinct values, range and most common values of each column, with counts only for free text and identifiers |
| `check_published.py` | For this repository only: figures quoted on the portfolio site, the GitHub profile README, carousels and calendar posts, against each project as published on GitHub |
| `check_deck.py` | For this repository only: a presentation deck against the PDF exported from it, before the PDF is published: cut-off labels, page count, speaker notes in the PDF, slides without notes or sources, pasted charts, speaking time |
| `check_release.py` | For this repository only, before each release: version stamps, Last Updated, Version History, tools, README tree and templates agree |

The pre-commit hooks run the notebook, figure and chart checks and a secrets scan on every commit; another hook refuses commits made directly on `main`, and a push hook warns when local `main` is behind GitHub. After each push, GitHub Actions runs the checks that need no raw data. Learning notes are private: `new_project.py` starts them in `~/analyst-knowledge-base/08-learning-notes/<project>.md`, outside the project repository.

---

## 📊 Projects Built with the Playbook

- [Fintech Credit Risk Analysis](https://github.com/HarjiiBoss/fintech-credit-risk-analysis) (Project 8)
- [Cookie Cats A/B Test](https://github.com/HarjiiBoss/cookie-cats-ab-test) (Project 9)
- [GA4 E-Commerce Funnel & Retention Analysis](https://github.com/HarjiiBoss/ga4-ecommerce-funnel-analysis) (Project 10)
- [Online Retail CRM Analytics](https://github.com/HarjiiBoss/online-retail-crm-analytics) (Project 11)
- [Mortgage Credit Risk & Expected Loss](https://github.com/HarjiiBoss/mortgage-credit-risk-expected-loss) (Project 12)

Each one follows the phases, checks and documentation standards of the version it was built with. The Project-Type Modules come from Projects 8 to 11.

---

# Workflow

Every project follows the same high-level workflow.

```text
Business Problem
        │
        ▼
Project Scoping
        │
        ▼
Data Preparation
        │
        ▼
Business Analysis
        │
        ▼
Method Selection
        │
        ▼
Advanced Analytics
        │
        ▼
Validation
        │
        ▼
Reporting
        │
        ▼
Communication
        │
        ▼
Publication
```

Each phase has:

- clear objectives,
- defined deliverables,
- quality checkpoints,
- and exit criteria.

---

# Core Principles

Every project built using this framework follows the same principles.

- Start with the business problem—not the data.
- Select the simplest method capable of answering the question.
- Preserve analytical evidence before modifying data.
- Document assumptions explicitly.
- Match conclusions to the strength of the evidence.
- Validate before interpreting.
- Communicate uncertainty honestly.
- Design analysis for decision-making.
- Prioritize transparency over unnecessary complexity.
- Keep every project reproducible.

---

# Repository Structure

```text
analytics-playbook/
│
├── README.md
├── LICENSE
│
├── .github/
│   └── workflows/
│       └── checks.yml
│
├── guide/
│   ├── QUICKSTART.md
│   └── Playbook_Quick_Start.docx
│
├── playbook/
│   └── DATA_ANALYSIS_PLAYBOOK.md
│
├── tools/
│   ├── new_project.py
│   ├── check_phase.py
│   ├── check_figures.py
│   ├── check_notebooks.py
│   ├── check_publication.py
│   ├── check_charts.py
│   ├── check_twbx.py
│   ├── sync_main.py
│   ├── protect_main.py
│   ├── profile_data.py
│   ├── check_published.py
│   ├── check_deck.py
│   └── check_release.py
│
└── templates/
    ├── README_template.md
    ├── PROJECT_INFO_template.md
    ├── .gitignore
    ├── .env.example
    ├── LICENSE
    ├── requirements.txt
    ├── figures-allow
    ├── pre-commit-config.yaml
    ├── pull_request_template.md
    ├── github-checks.yml
    ├── take_home_template.md
    │
    ├── docs/
    │   ├── documentation_index_template.md
    │   ├── data_dictionary_template.md
    │   ├── project_glossary_template.md
    │   ├── assumption_register_template.md
    │   ├── cleaning_log_template.md
    │   ├── security_notes_template.md
    │   ├── tableau_blueprint_template.md
    │   ├── tableau_build_guide_template.md
    │   ├── house_style_template.md
    │   ├── published_surfaces_template.md
    │   └── charts_template.md
    │
    ├── notebooks/
    │   ├── notebook_template.ipynb
    │   ├── analysis_template.ipynb
    │   └── report_charts_template.ipynb
    │
    ├── phases/
    │   ├── phase_00_setup_template.md
    │   ├── phase_01_data_preparation_template.md
    │   ├── phase_02_business_analysis_template.md
    │   ├── phase_03_method_selection_template.md
    │   ├── phase_04_advanced_analysis_template.md
    │   └── phase_05_reporting_template.md
    │
    ├── reports/
    │   ├── executive_summary_template.md
    │   └── presentation_notes_template.md
    │
    └── sql/
        └── sql_template.sql
```

Phases are numbered 0 to 5, and each phase template's number matches its phase.

---

# Who This Repository Is For

This repository is intended for anyone who wants a structured approach to analytics work, including:

- Data Analysts
- Business Intelligence Analysts
- Product Analysts
- CRM Analysts
- Credit Risk Analysts
- Analytics Engineers
- Students building portfolios
- Career changers entering analytics

---

# Relationship to the Analyst Knowledge Base

This repository focuses on **how analytical work should be performed**.

Its companion repository, **analyst-knowledge-base** (private, formerly Financial Model Foundation), focuses on **the analytical methods and modelling concepts themselves**.

Together they form a complementary learning system.

| Repository | Focus |
|------------|-------|
| **Data Analysis Playbook** | Workflow, documentation, reporting, communication, operational standards |
| **analyst-knowledge-base** | Statistics, predictive modelling, forecasting, experimentation, financial analytics, analytical frameworks |

---

# Why This Repository Exists

Many analytics portfolios demonstrate technical skills.

Few demonstrate **how the work is actually organised, validated, documented, and communicated**.

This repository attempts to bridge that gap by documenting a repeatable process that can be applied across industries, datasets, and business domains.

The goal is not simply to complete analytics projects.

The goal is to build projects that are:

- Reproducible
- Transparent
- Technically defensible
- Business-focused
- Easy to maintain
- Easy to review

---

# License

This project is released under the [MIT License](LICENSE).

You are welcome to use, adapt, and improve the framework with appropriate attribution.

---

## Continuous Improvement

This playbook is intentionally a living document.

As new projects introduce better analytical methods, documentation practices, or communication techniques, the framework will continue to evolve.

Every improvement is recorded in the playbook's version history to ensure the methodology remains transparent, reproducible, and continuously refined.
