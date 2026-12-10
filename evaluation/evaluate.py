"""Evaluate the unchanged application rankers against complete reference labels.

Run from any directory: python evaluation/evaluate.py
The reference labels are provisional; they are not independent human judgments.
"""

import argparse
import csv
import hashlib
import json
import platform
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
RESULT_FIELDS = [
    "run_id", "system", "corpus_version", "code_commit", "settings_path",
    "query_count", "ranking_depth", "p_at_5", "mrr", "hit_at_5", "oracle_p_at_5", "notes",
]


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_inputs(questions, judgments, passages):
    """Reject incomplete labels rather than silently treating unjudged as zero."""
    if not questions or not passages:
        raise ValueError("Questions and passages must both be nonempty.")
    passage_by_id = {}
    for passage in passages:
        passage_id = passage["passage_id"]
        if not passage_id or passage_id in passage_by_id:
            raise ValueError(f"Duplicate or empty passage_id: {passage_id!r}")
        passage_by_id[passage_id] = passage
    question_by_id = {}
    for question in questions:
        query_id = question.get("query_id", "").strip()
        if not query_id or query_id in question_by_id:
            raise ValueError(f"Duplicate or empty query_id: {query_id!r}")
        if not question.get("question", "").strip():
            raise ValueError(f"Empty question: {query_id}")
        if question.get("split") != "eval":
            raise ValueError(f"This run requires split=eval: {query_id}")
        context = (question.get("degree_program"), question.get("catalog_year"))
        if not all(context) or not any(
            (p.get("degree_program"), p.get("catalog_year")) == context
            for p in passages
        ):
            raise ValueError(f"Question context is absent from corpus: {query_id}")
        question_by_id[query_id] = question

    labels = {}
    for judgment in judgments:
        key = (judgment.get("query_id"), judgment.get("passage_id"))
        if key[0] not in question_by_id or key[1] not in passage_by_id:
            raise ValueError(f"Unknown query/passage in judgments: {key}")
        if key in labels:
            raise ValueError(f"Duplicate judgment: {key}")
        if judgment.get("relevance") not in {"0", "1"}:
            raise ValueError(f"Relevance must be 0 or 1: {key}")
        if judgment.get("supports_requested_information") not in {"yes", "partial", "no"}:
            raise ValueError(f"Support must be yes, partial, or no: {key}")
        if not judgment.get("judge", "").strip():
            raise ValueError(f"Missing label provenance in judge: {key}")
        if judgment["relevance"] == "1":
            question = question_by_id[key[0]]
            passage = passage_by_id[key[1]]
            if any(question[field] != passage.get(field) for field in ("degree_program", "catalog_year")):
                raise ValueError(f"Relevant passage has mismatched context: {key}")
        labels[key] = judgment

    for query_id in question_by_id:
        missing = [pid for pid in passage_by_id if (query_id, pid) not in labels]
        if missing:
            raise ValueError(f"Missing judgments for {query_id}: {', '.join(missing)}")
        if not any(labels[(query_id, pid)]["relevance"] == "1" for pid in passage_by_id):
            raise ValueError(f"Question has no relevant reference passage: {query_id}")
    return labels


def score_ranking(query_id, ranking, labels):
    """P@5 uses five slots; MRR uses every result returned by full-depth search."""
    seen = set()
    relevance = []
    for result in ranking:
        passage_id = result["passage_id"]
        if passage_id in seen:
            raise ValueError(f"Duplicate result in ranking: {passage_id}")
        seen.add(passage_id)
        key = (query_id, passage_id)
        if key not in labels:
            raise ValueError(f"Missing judgment for returned passage: {key}")
        relevance.append(int(labels[key]["relevance"]))
    reciprocal_rank = next(
        (1 / rank for rank, relevant in enumerate(relevance, 1) if relevant), 0.0
    )
    relevant_count = sum(int(row["relevance"]) for key, row in labels.items() if key[0] == query_id)
    return {
        "p_at_5": sum(relevance[:5]) / 5,
        "reciprocal_rank": reciprocal_rank,
        "hit_at_5": int(any(relevance[:5])),
        "oracle_p_at_5": min(relevant_count, 5) / 5,
        "total_relevant": relevant_count,
        "first_relevant_rank": next((i for i, value in enumerate(relevance, 1) if value), ""),
        "returned_count": len(ranking),
    }


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_csv(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def display_path(path):
    try:
        return str(Path(path).resolve().relative_to(ROOT))
    except ValueError:
        return str(Path(path).resolve())


def run(corpus_path, questions_path, judgments_path, settings_path, output_dir):
    # Import here so metric tests do not need to build indexes or inspect rankings.
    from illiniinfo.interface_backend import load_documents
    from illiniinfo.retrieval import RetrievalIndex

    settings = json.loads(Path(settings_path).read_text(encoding="utf-8"))
    if settings["systems"] != ["tfidf", "bm25"] or settings["ranking_depth"] != "full":
        raise ValueError("This protocol evaluates tfidf and bm25 at full ranking depth.")
    if settings["precision_cutoff"] != 5:
        raise ValueError("This protocol uses Precision@5.")
    documents = load_documents(Path(corpus_path).read_bytes())
    index = RetrievalIndex(documents)
    questions = read_csv(questions_path)
    judgments = read_csv(judgments_path)
    labels = validate_inputs(questions, judgments, index.passages)

    file_paths = [
        corpus_path, questions_path, judgments_path, settings_path, Path(__file__),
        ROOT / "src/illiniinfo/preprocessing.py", ROOT / "src/illiniinfo/indexing.py",
        ROOT / "src/illiniinfo/retrieval.py", ROOT / "src/illiniinfo/interface_backend.py",
    ]
    hashes = {display_path(path): sha256(path) for path in file_paths}
    package_versions = {name: version(name) for name in ("scikit-learn", "bm25s", "numpy", "scipy")}
    run_id = "reference-v1-" + hashlib.sha256(
        json.dumps({"files": hashes, "python": platform.python_version(), "packages": package_versions}, sort_keys=True).encode()
    ).hexdigest()[:12]
    corpus_version = "sha256:" + sha256(corpus_path)
    code_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    notes = "Provisional source-reference labels; independent human review pending; no ranker tuning."
    summary, per_query, rankings = [], [], []
    for system in settings["systems"]:
        system_scores = []
        for question in questions:
            query_id = question["query_id"]
            # The production rankers discard zero scores, even at full depth.
            ranking = index.search(question["question"], method=system, top_k=len(index.passages))
            scores = score_ranking(query_id, ranking, labels)
            system_scores.append(scores)
            per_query.append({"system": system, "query_id": query_id, **scores})
            for rank, passage in enumerate(ranking, 1):
                judgment = labels[(query_id, passage["passage_id"])]
                rankings.append({
                    "system": system, "query_id": query_id, "rank": rank,
                    "passage_id": passage["passage_id"], "score": passage["score"],
                    "relevance": judgment["relevance"],
                    "supports_requested_information": judgment["supports_requested_information"],
                })
        summary.append({
            "run_id": run_id, "system": system, "corpus_version": corpus_version,
            "code_commit": code_commit,
            "settings_path": display_path(settings_path), "query_count": len(questions),
            "ranking_depth": "full",
            "p_at_5": sum(s["p_at_5"] for s in system_scores) / len(questions),
            "mrr": sum(s["reciprocal_rank"] for s in system_scores) / len(questions),
            "hit_at_5": sum(s["hit_at_5"] for s in system_scores) / len(questions),
            "oracle_p_at_5": sum(s["oracle_p_at_5"] for s in system_scores) / len(questions),
            "notes": notes,
        })

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "results.csv", RESULT_FIELDS, summary)
    write_csv(output_dir / "per_query.csv", [
        "system", "query_id", "p_at_5", "reciprocal_rank", "hit_at_5", "oracle_p_at_5", "total_relevant", "first_relevant_rank", "returned_count",
    ], per_query)
    write_csv(output_dir / "rankings.csv", [
        "system", "query_id", "rank", "passage_id", "score", "relevance", "supports_requested_information",
    ], rankings)
    manifest = {
        "run_id": run_id, "code_commit": code_commit, "retrieval_baseline_commit": settings["retrieval_code_commit"],
        "file_sha256": hashes, "python_version": platform.python_version(),
        "package_versions": package_versions,
        "record_count": len(documents), "passage_count": len(index.passages),
        "query_count": len(questions), "judgment_count": len(judgments),
        "judgment_status": settings["judgment_status"],
        "human_review_status": settings["human_review_status"],
        "ranker_parameters": {
            "tfidf": {key: str(value) if isinstance(value, type) else value for key, value in index.tfidf.vectorizer.get_params().items()},
            "bm25": {key: getattr(index.bm25.index, key) for key in ("k1", "b", "delta", "method", "idf_method")},
        },
        "ranking_policy": "Unchanged application order; request all passages and retain positive scores only. Native library ordering breaks ties.",
        "notes": notes,
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for row in summary:
        print(f"{row['system']}: questions={len(questions)}, P@5={row['p_at_5']:.6f}, MRR={row['mrr']:.6f}")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=ROOT / "data/documents.json")
    parser.add_argument("--questions", type=Path, default=ROOT / "evaluation/questions.csv")
    parser.add_argument("--judgments", type=Path, default=ROOT / "evaluation/judgments.csv")
    parser.add_argument("--settings", type=Path, default=ROOT / "evaluation/settings.json")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "evaluation")
    args = parser.parse_args()
    run(args.corpus, args.questions, args.judgments, args.settings, args.output_dir)


if __name__ == "__main__":
    main()
