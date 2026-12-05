# Interface tests

Install the [interface dependencies](../README.md#running-the-project) and run the following command from the repository root.

```bash
python -m unittest discover -s tests
```

The tests cover preprocessing and both rankers, the interface preview and mocked searches, and JSON/JSONL file loading through the actual Streamlit entry point with both real rankers. Integration checks include source metadata, missing years, empty searches, invalid files, recovery after a file change, cache reuse, and isolation from other corpora and the legacy retrieval API.

Tests use small synthetic documents and run without downloading sources. Evaluating ranking quality requires the team's collected passages and relevance judgments.
