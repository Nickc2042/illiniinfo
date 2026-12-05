# Project plan

Source research has started. This plan outlines the remaining work. Responsibilities and milestone dates still need team confirmation.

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

Collect verified text from official sources, clean it, and create passages for TF-IDF and BM25 indexing. The interface will display ranked passages with citations. Generated answers are optional.

## Scope

Cover any undergrad CS requirements, related coursework, and appropriate pages from the catalog and policies. We propose a focus on the Grainger Computer Science BS and its 2026-2027 catalog.

For now, defer all other broader-degree work, such as Course Explorer, personal audits, or generated summaries until the core workflow and evaluation work.

Also, identify what is the first source and section in the review as pending, optional, or excluded from the sources.

## Shared data format

Agree on the document and passage identifiers, source URL, title, heading, passage content, catalog year, and collection date.

Maintain tables, footnotes, course options, and exceptions. Ensure programs and catalog years are separate also mark years that are unknown.

Completed, when the workflow has been recorded, consistency is established, and any missing or duplicated sources have been identified.

## Evaluation plan

Draft around 25–30 questions along with the question IDs and context regarding relevant program/year. Use the same corpus, passages, questions and judgment rules for both rankers.

### Relevance judgments

Label passages relevant (1) or nonrelevant (0). Also leave missing judgments unjudged. And judge both rankers’ top five results and additional results needed to locate the first relevant passage within the reported depth.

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

Then separate the tuning and evaluation questions and finalise the protocol. Evaluation will happen. However, the results of evaluation will not be presented.

## Submission

Each member contributes documentation and presentation material. Include measured results, limitations, reproduction instructions, and final submission links.

## Open decisions

| Decision | Status | Owner |
| --- | --- | --- |
| CS program | Confirm degree coverage | All |
| Catalog years | Confirm editions and unknown-year handling | All |
| Corpus | Confirm sources and collection size | Nick + team |
| Data format | Confirm passage boundaries and shared fields | All |
| Evaluation rules | Proposed above; team review pending | All |
| Dependencies | Declare scikit-learn and bm25s; agree on versions | All |
| Dates | Confirm deadlines and milestones | Nick |
