# Quantitative retrieval evaluation

This is a 25-question, in-corpus **source-reference pilot** comparing the application's unchanged TF-IDF and BM25 rankers. It uses the included 31 records and their 58 passages from four official 2026-2027 catalog sources. The relevance labels are provisional and need team review; this is not an independently collected human-judged benchmark.

## Reproduce

From the repository root, with Python 3.12:

```bash
python -m pip install -r requirements-ui.txt -c evaluation/constraints.txt
python evaluation/evaluate.py
python -m unittest discover -s tests -v
```

The evaluator writes `results.csv`, `per_query.csv`, `rankings.csv`, and `manifest.json` into this directory. Use `--output-dir /tmp/illiniinfo-evaluation` to keep the committed outputs unchanged. Input paths can also be supplied with `--corpus`, `--questions`, `--judgments`, and `--settings`.

The manifest records input and source-code SHA-256 hashes, the execution commit, the original retrieval baseline, package versions, and instantiated ranker parameters. A rerun from another commit can change commit metadata; compare input hashes, rankings, and metric values. Native library tie ordering can differ across dependency versions, so use the recorded versions when reproducing the run.

## Protocol

- Freeze the questions and labels before scoring either system. Do not tune ranker parameters or rewrite questions after seeing results. Both systems receive identical questions verbatim and search the same passages.
- Cover degree requirements and exceptions (13 questions), CS courses (6), MATH courses (3), and writing/language requirements (3). Each question has a known answer in this collection; out-of-scope and unanswerable questions are not evaluated.
- Give every question-passage pair an explicit relevance label: 25 x 58 = 1,450 labels. A missing label is an error, not a negative. Relevant passages must themselves contain the information requested by the question; a course-name match alone is insufficient. Separate support labels distinguish complete, partial, and absent support. Partial support does not meet the strict binary relevance criterion.
- Keep the application's preprocessing, ranker defaults, positive-score filter, and native tie ordering unchanged. Request all 58 positions, retaining all positive-score results returned by each ranker.
- **Precision@5:** relevant results in the first five positions divided by five. Missing returned positions contribute zero. Average over all 25 questions.
- **MRR:** mean reciprocal rank of the first relevant result over the full returned ranking. No returned relevant result contributes zero. This is not MRR@5.
- **Hit@5:** fraction of questions with at least one relevant result in the first five positions.
- **Oracle P@5:** mean of `min(total relevant passages, 5) / 5`. This reference-label ceiling helps interpret Precision@5 when only one answer-bearing passage exists.

See [the question criteria and expected evidence](reference_notes.md) for passage-level decisions. The runner checks identifiers, duplicate labels, complete coverage, context, and allowed label values before scoring.

## Results

Run `reference-v1-41e3ea24bb2a`, using the frozen evaluator and dataset at commit `c29dea41402a0e578fa41880f5f5d0f50abab8d9`:

| System | Questions | Precision@5 | MRR (full returned ranking) | Hit@5 | Oracle P@5 |
| --- | --- | --- | --- | --- | --- |
| TF-IDF | 25 | 0.296000 | 0.933333 | 1.000000 | 0.304000 |
| BM25 | 25 | 0.264000 | 0.926667 | 1.000000 | 0.304000 |

Both systems place a relevant passage first for 22 of the 25 questions, and within the first three for every question. TF-IDF scores slightly higher on this particular reference set; the small, constructed sample does not establish a general ranking advantage.

The app's separate `top_k=5` searches were also checked. BM25 can select different equal-score passage IDs when requesting five results instead of the full ranking; for these 25 questions, P@5, Hit@5, and the first relevant rank remain unchanged. The retained rankings use the documented full-depth request.

The measured system comparison is in [results.csv](results.csv); [per_query.csv](per_query.csv) explains each question, and [rankings.csv](rankings.csv) retains all returned passage identifiers and scores. These files are produced by the command above, rather than entered by hand.

## Interpretation and limits

Questions were constructed from this small collection, not sampled from real student usage or unseen documents. Results describe performance against these provisional references only. Team members still need to review the labels before treating the pilot as a manually judged evaluation.

Twenty-one questions have one relevant passage, so their maximum possible P@5 is 0.2. One question has two relevant passages, and three technical-elective questions have ten answer-bearing passages because the corpus repeats the same catalog rules across focus-area records. The resulting mean ceiling is 0.304. Those repeated hits are not independent sources. No deduplication is applied, matching the app. Report the ceiling alongside P@5 and interpret both P@5 and MRR within this limited corpus.

The strict relevance criteria require the requested facts to be present in the returned passage; a split that separates conditions or exceptions can therefore reduce scores. Search results are evidence passages, not generated answers or a substitute for checking the official catalog. These results do not establish general superiority of either ranker.

## Files and review

| File | Purpose |
| --- | --- |
| `questions.csv` | Frozen question text, program/year, and evaluation split |
| `judgments.csv` | Complete provisional passage relevance and evidence-support labels |
| `reference_notes.md` | Expected answers, explicit criteria, input hashes, and limitations |
| `evaluate.py`, `settings.json` | Reproducible runner and fixed protocol |
| `constraints.txt` | Versions of the numerical/ranking dependencies used for this run |
| `results.csv` | Aggregate metrics for each ranker |
| `per_query.csv`, `rankings.csv` | Per-question diagnostics and complete returned rankings |
| `manifest.json` | Reproducibility hashes, commit references, versions, and settings |

To review: inspect the criteria and positive passages, then check the remaining passages for missed evidence. If labels are revised, record the revision, update the reference hashes, and rerun both systems. Do not keep old scores after changing the labels.
