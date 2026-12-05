# IlliniInfo

**University Information Assistant for Students**

A CS 410 information retrieval project at the University of Illinois Urbana-Champaign.

## Status

Sources, source sections, evaluation templates, and the project code are here. Preprocessing, TF-IDF and BM25 search, and the Streamlit interface have been included.

Nevertheless, live search is not yet working. First of all, we don't have our collected data in the system. Moreover, application startup does not load any data or build retrieval indexes.

There is also an example preview interface which appears only when the retrieval module is absent. However, once the retrieval module is present and its dependencies are installed, the interface enables search even without initialized indexes. As a result, searches return no results.

## Goal

Help UIUC students find relevant passages about undergraduate Computer Science degree requirements and related course information, with official source links and catalog-year context.

Our prototype will compare TF-IDF and BM25 over a small collection of public Academic Catalog pages and selected university policy sections. A Streamlit interface will display ranked passages and citations.

Initial source research focuses on Grainger Computer Science BS and the 2026-2027 catalog. The team still needs to confirm this scope.

## Core scope

- Select relevant official public sources.
- Collect text and source details in a shared dataset.
- Divide the text into passages while preserving headings, URLs, catalog years, and relevant exceptions.
- Implement and compare TF-IDF and BM25 using the same passages.
- Display ranked passages with citations through Streamlit.
- Evaluate approximately 25-30 representative questions using manual relevance judgments, Precision@5, and mean reciprocal rank.
- Check whether displayed passages support the requested information.

Broader degree coverage, Course Explorer integration, and generated summaries are optional extensions after the core workflow functions.

## Team

| Member | Tentative responsibility |
| --- | --- |
| Nick Chaudhari | Coordination, source collection, and organization |
| Kayetan Jarzabek | Preprocessing, indexing, and retrieval |
| Yoyo Lin | Interface development and integration |
| All members | Evaluation, testing, documentation, and presentation |

Responsibilities remain tentative until the team confirms them.

## Start here

1. Read the [proposal](docs/proposal.md).
2. Review the [source inventory](data/nick_source_manifest.csv), [section inventory](data/nick_section_inventory.csv), and [source review](docs/nick_source_review.md).
3. Review the [project plan](docs/project-plan.md), [backlog](docs/backlog.md), and [open decisions](docs/decisions.md).
4. Use the [contribution workflow](CONTRIBUTING.md) for future changes.
5. Refer to the [setup guide](docs/setup.md) for repository and team setup instructions.

## Repository layout

| Path | Purpose |
| --- | --- |
| `docs/` | Proposal, source review, project plans, decisions, and report template |
| `data/` | Source and section inventories, plus collection guidance |
| `src/illiniinfo/` | Preprocessing, TF-IDF and BM25 indexing/retrieval, Streamlit interface, and result adapter |
| `evaluation/` | Question, judgment, and results templates |
| `tests/` | Preprocessing, indexing, retrieval, and Streamlit interface tests |
| `reports/` | Reserved for experiment reports and presentation links |

## Running the project

(Optional - but recommended) From the repository root, create and activate a Python 3.12 virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install dependencies and start the interface:

```bash
python -m pip install -r requirements-ui.txt scikit-learn bm25s
python -m streamlit run src/illiniinfo/app.py
```

Open the local URL printed in the terminal. Live search currently returns no results because startup does not load data or initialize indexes.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

Open the local URL printed by Streamlit. The preview works before a passage index is available. See the [interface and retrieval handoff](src/illiniinfo/README.md) for the proposed search function and result fields. To run the [interface tests](tests/README.md), use `python -m unittest discover -s tests`.

## Submission links

- Code and documentation: https://github.com/Nickc2042/illiniinfo
- Presentation: Pending. We will add the Illinois MediaSpace link when available.

## Project context

IlliniInfo is a student research project. Search results will retain official source links and applicable catalog-year information.

The team has not selected a software license.
