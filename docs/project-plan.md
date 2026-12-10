# Project plan

Source collection is complete for four core sources, with 31 records in `data/documents.json`. This plan outlines the remaining work. Responsibilities and milestone dates still need team confirmation.

## Milestones

| Order | Milestone | Tentative lead | Completion condition |
| --- | --- | --- | --- |
| 1 | Scope agreed | Nick + team | Program, catalog year, sources, data fields, and evaluation rules agreed |
| 2 | Corpus ready | Nick + Kayetan | Reproducible source text and passages with source metadata |
| 3 | Retrieval ready | Kayetan | Both rankers use the same passages and result format |
| 4 | Interface ready | Yoyo | Ranked passages display official links, headings, and catalog years |
| 5 | Evaluation complete | Everyone | About 25–30 judged questions, ranking metrics, and passage-support checks |
| 6 | Submission ready | Everyone | Setup, documentation, presentation, and submission links complete |

## Planned workflow

Collect verified text from official sources, clean it, and create passages for TF-IDF and BM25 indexing. The interface displays ranked passages with citations. Generated answers are optional.

## Scope

Cover undergraduate CS requirements, related coursework, and appropriate pages from the catalog and policies. Nick’s collection focuses on the Grainger Computer Science BS and its 2026-2027 catalog. The team still needs to confirm this scope.

The four collected sources cover CS BS requirements, selected CS courses, selected MATH courses, and undergraduate writing and language requirements. Course descriptions provide supporting information and do not independently establish degree requirements.

For now, defer all other broader-degree work, such as Course Explorer, personal audits, or generated summaries until the core workflow and evaluation work.

The Student Code remains pending edition verification. PHYS descriptions and external Technical GPA guidance remain optional and uncollected. Math & CS requirements and catalog homepage text are excluded from the searchable collection. Source and section decisions are recorded in the inventories and [source review](nick_source_review.md).

## Shared data format

Collected records include document identifiers, source URL, title, heading, text, catalog year, and collection date. Preprocessing creates passage identifiers from the document identifiers. Confirm passage boundaries and shared fields with the team.

Maintain tables, footnotes, course options, and exceptions. Ensure programs and catalog years are separate and mark years that are unknown.

The current preprocessing produces 58 passages using chunks of up to 150 words. Review passage boundaries because splitting can separate requirements from exceptions.

Source PDFs, capture metadata, and record-to-source locations are retained in `data/raw/2026-12-05/`, `data/source_captures.json`, and `data/collection_log.json`. The application supports corpus loading; set `ILLINIINFO_CORPUS_PATH=data/documents.json` to use this collection.

The handoff is complete when the workflow has been recorded, consistency is established, and any missing or duplicated sources have been identified.

## Evaluation plan

The [evaluation directory](../evaluation/README.md) now includes a reproducible 25-question source-reference comparison of both unchanged rankers. Questions and passage labels are fixed before scoring. These labels are provisional and need team review; this pilot does not claim completion of the independently reviewed relevance judgments originally planned below.

Draft around 25–30 questions along with the question IDs and context regarding relevant program/year. Use the same corpus, passages, questions and judgment rules for both rankers.

### Relevance judgments

Label passages relevant (1) or nonrelevant (0). Leave missing judgments unjudged. Judge both rankers’ top five results and additional results needed to locate the first relevant passage within the reported depth.

### Precision@5

For each question:

Precision@5 = number of relevant passages in the top five / 5

If fewer than five passages return, missing positions contribute zero. We will average the per-question scores.

### Mean reciprocal rank

For each question:

Reciprocal rank = 1 / rank of the first relevant passage

The score is zero if no relevant passage appears within the evaluated ranking depth.

MRR is the average reciprocal rank across questions. If we limit evaluation to depth k, we will report MRR@k and state k.

### Passage support

We will separately check whether displayed passages support the requested information and match the question’s program and catalog-year context.

### Evaluation controls

Before scoring, decide in advance on how to handle duplicate questions, several relevant passages, ambiguous questions, and questions that aren't addressed in the passage.

Then separate the tuning and evaluation questions and finalise the protocol. Present measured results after relevance judgments and evaluation are complete.

## Submission

Each member contributes documentation and presentation material. Include measured results, limitations, reproduction instructions, and final submission links.

## Open decisions

| Decision | Status | Owner |
| --- | --- | --- |
| CS program | Nick’s collection covers Grainger CS BS; team confirmation pending | All |
| Catalog years | 2026-2027 recorded for the four captured sources; policy edition and unknown-year handling need review | All |
| Corpus | Four sources and 31 records collected; team review pending | Nick + team |
| Data format | Collection fields documented; passage boundaries and shared fields need team review | All |
| Evaluation rules | Proposed above; team review pending | All |
| Dependencies | scikit-learn and bm25s declared in requirements-ui.txt; agree on reproducible versions | All |
| Dates | Confirm deadlines and milestones | Nick |
