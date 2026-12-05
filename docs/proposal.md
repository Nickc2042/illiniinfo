#project #proposal #information-retrieval #university-search #question-answering #document-ranking #progress

**Project Title:** University Information Assistant for Students

**Team Members:** Nick Chaudhari (nchau39), Kayetan Jarzabek (kayetan2), Yoyo Lin (yoyolin2)

**Project Coordinator:** Nick Chaudhari (nchau39)

## Project Description:

IlliniInfo will help UIUC students find academic information through a search interface that returns relevant passages and links to official sources. Our initial focus will be undergraduate Computer Science degree requirements and related course information. Students often navigate multiple university pages to understand requirements; our tool will bring supporting information together while preserving its source and context. Compared with browsing individual university pages, IlliniInfo will bring relevant degree and policy passages together in one search interface, with citations and catalog-year context.

For a manageable prototype, we will curate a small collection of public Academic Catalog pages and selected university policy sections relevant to these questions. We will clean and divide documents into searchable passages, retain headings and catalog-year information, and compare TF-IDF and BM25 ranking. A Streamlit interface will accept student questions and display ranked passages with citations. This approach emphasizes verifiable evidence rather than unsupported answers.

We will evaluate approximately 25-30 representative questions using manually judged relevance, Precision@5, and mean reciprocal rank. We will also check whether displayed passages support the requested information. Broader degree coverage, Course Explorer integration, and generated summaries are optional extensions after the core search workflow functions.

Tentatively, Nick will lead collection and preprocessing, Kayetan will implement indexing and retrieval, and Yoyo will lead interface development. All members will contribute to evaluation, testing, and documentation.

## Progress Report:

We organized nine official sources, reviewed selected sections from four catalog PDFs, and identified 18 sections or course entries for collection. We developed a Streamlit interface prototype with ranking options, passage cards, official links, and catalog-year labels. We also implemented an initial TF-IDF index using cosine similarity. All six tests passed, covering interface behavior and a basic retrieval example. The interface uses illustrative records, and the retrieval test uses three sample passages.

### Remaining tasks:

We need to confirm the degree program and catalog edition, collect source text, implement preprocessing and BM25, and connect retrieval to the interface. We will evaluate approximately 25–30 questions using Precision@5 and MRR, review passage support, and prepare the presentation.

### Challenges:

Some catalog HTML pages returned access errors, so we used official PDF text for the initial review. We still need to verify source editions and preserve headings, tables, footnotes, and exceptions. Integration requires converting passage positions and scores into records containing passage text and source information.

## Project Code + Documentation Submission Link:

https://github.com/Nickc2042/illiniinfo

## Project Presentation Submission Link:

https://mediaspace.illinois.edu/.... (To be completed later)
