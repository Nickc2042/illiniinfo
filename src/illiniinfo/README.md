# Search interface

Start the [Streamlit app from the repository root](../../README.md#running-the-project). It loads the configured corpus and builds both rankers automatically. If the file is missing, search is disabled and the page shows labeled example cards. Empty files, malformed records, and index-building errors display feedback and clear previous search results.

## Corpus file

Place collected text in `data/documents.jsonl`. Alternatively, point `ILLINIINFO_CORPUS_PATH` at a JSON or JSONL file. Relative paths start at the repository root, and absolute paths are supported. UTF-8 files can contain a JSON array of records or one complete JSON object per line.

Each record represents one source section, with these required nonempty string fields.

| Field | Content |
| --- | --- |
| `document_id` | Unique section ID. For multiple sections from one page, use distinct IDs such as `UIUC-CS-002-CS225` and `UIUC-CS-002-CS374`. |
| `title` | Official source title |
| `text` | Collected section text, including relevant conditions and exceptions |
| `source_url` | Official Illinois HTTP or HTTPS URL, including a section anchor when available |

Optional string fields are `heading`, `catalog_year`, `degree_program`, and `collection_date`. Missing, blank, or null catalog years display as `Unknown`. Supply a verified edition when available. For example, the following JSON array illustrates the input format. Replace its illustrative text with the collected section text.

```json
[
  {
    "document_id": "UIUC-CS-002-CS225",
    "title": "CS - Computer Science",
    "heading": "CS 225",
    "text": "Replace with the collected CS 225 section text.",
    "source_url": "https://catalog.illinois.edu/courses-of-instruction/cs/",
    "catalog_year": null,
    "collection_date": "2026-12-05"
  }
]
```

The source inventory CSV describes collection targets. The application needs the text records above to search those sources. Local default corpus files are ignored by Git, in keeping with the contribution workflow.

The loader validates every record before indexing and rejects duplicate section IDs. Indexes are cached by file contents, with two versions retained in memory. Each cached search owns its passages and rankers. A different corpus or a call to the legacy module API cannot replace its data. File changes take effect on the next Streamlit interaction and clear displayed results from the previous version.

## Team handoff

- Nick can export the selected official sections in this format, verify their program and catalog editions, and document the collection source and reproduction steps. Put the file at the default path or share its location for the environment setting.
- Kayetan can review the small `RetrievalIndex` wrapper and confirm the current 150-word passage boundaries on the actual sections, especially tables and prerequisite exceptions. His existing preprocessing and ranking implementations are reused, and `buildIndexes(docs)` and `search(query, *, method, top_k)` remain available for scripts and evaluation.
- After the corpus arrives, run the same questions with both rankers, compare displayed IDs and order with retrieval output, and check the official links and year labels. Complete relevance judgments and metrics using the team's evaluation files.

## Connecting the rankers

The interface uses a corpus-owned `RetrievalIndex(docs).search(query, *, method, top_k)` from `src/illiniinfo/retrieval.py`. It passes a trimmed question, a method of `"tfidf"` or `"bm25"`, and a maximum result count (five by default). Results stay in the ranker's order. An empty result means there are no matching passages in the loaded corpus.

For existing standalone scripts, call `buildIndexes(docs)` before the module-level `search()`. Both entry points use the same preprocessing and ranker classes as the interface.

| Result field | What the interface uses |
| --- | --- |
| `passage_id` | Stable ID for identifying a passage during evaluation |
| `title` | Source document title |
| `text` | Complete passage, including line breaks, footnotes, and exceptions |
| `source_url` | Official Illinois HTTP or HTTPS URL, with a section anchor when available |
| `heading` | Section or course heading, if available |
| `catalog_year` | Edition attached to the passage. Missing or blank values display as “Unknown.” |
| `document_id`, `degree_program`, `collection_date` | Optional source details, shown when supplied |

The first four fields require nonempty strings. Optional fields may be omitted or set to `None`. An example record follows.

```python
{
    "passage_id": "example-cs-225",
    "title": "CS - Computer Science",
    "heading": "CS 225",
    "text": "Illustrative passage text.",
    "source_url": "https://catalog.illinois.edu/courses-of-instruction/cs/",
    "catalog_year": None,
    "document_id": "UIUC-CS-002",
}
```

Once both indexes and the real passages are available, run the same question with each ranker. Compare the displayed order and IDs with each ranker’s output, open a citation, and check the displayed heading, passage, and catalog edition against that source.
