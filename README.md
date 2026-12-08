# IlliniInfo

**University Information Assistant for Students**

A CS 410 information retrieval project at the University of Illinois Urbana-Champaign.

## Status

The application loads collected JSON or JSONL documents, prepares passages, builds TF-IDF and BM25 indexes, and displays ranked passages with citations. Indexes are reused while the file contents stay the same.

The repository currently contains source inventories and evaluation templates. Supply the collected text using the [corpus format](src/illiniinfo/README.md#corpus-file). Until the corpus file is available, the interface displays labeled examples with search disabled. Empty or invalid files display an error.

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
3. Review the [project plan and open decisions](docs/project-plan.md).
4. Use the [contribution workflow](CONTRIBUTING.md) for future changes.

## Repository layout

| Path | Purpose |
| --- | --- |
| `docs/` | Proposal, source review, and project plan |
| `data/` | Source and section inventories, plus collection guidance |
| `src/illiniinfo/` | Preprocessing, TF-IDF and BM25 indexing/retrieval, Streamlit interface, and result adapter |
| `evaluation/` | Question, judgment, and results templates |
| `tests/` | Preprocessing, indexing, retrieval, and Streamlit interface tests |

## Running the project

(Optional - but recommended) From the repository root, create and activate a Python 3.12 virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install dependencies and start the interface:

```bash
python -m pip install -r requirements-ui.txt
ILLINIINFO_CORPUS_PATH=data/documents.json python -m streamlit run src/illiniinfo/app.py
```

Run these commands from the repository root. The environment variable selects the included collection in `data/documents.json` and enables live search.

To search a different collection, replace `data/documents.json` in the command above with the path to your JSON or JSONL file. Relative corpus paths are resolved from the repository root. See the corpus format and data handoff for the required fields and a complete record example.

Open the local URL printed in the terminal. Startup initializes both rankers using the same corpus. Changing the corpus file reloads the indexes on the next interaction and clears results from the previous version.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The tests include file-to-interface searches with both real rankers, corpus validation, reloads, independent indexes, and the existing retrieval and interface checks. Ranking quality still requires collected documents and manual relevance judgments.

## Submission links

- Code and documentation: https://github.com/Nickc2042/illiniinfo
- Presentation: Pending. We will add the Illinois MediaSpace link when available.

## Project context

IlliniInfo is a student research project. Search results will retain official source links and applicable catalog-year information.

The team has not selected a software license.
