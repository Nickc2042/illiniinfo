"""Verify evaluation conventions on small, explicitly labeled examples."""

import importlib.util
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


SPEC = importlib.util.spec_from_file_location(
    "evaluation_runner", Path(__file__).resolve().parents[1] / "evaluation/evaluate.py"
)
evaluation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(evaluation)


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.questions = [{
            "query_id": "q1", "question": "Which passage answers the question?",
            "degree_program": "CS BS", "catalog_year": "2026-2027", "split": "eval",
        }]
        self.passages = [
            {"passage_id": f"p{i}", "degree_program": "CS BS", "catalog_year": "2026-2027"}
            for i in range(1, 8)
        ]
        self.judgments = [{
            "query_id": "q1", "passage_id": passage["passage_id"],
            "relevance": "1" if passage["passage_id"] == "p7" else "0",
            "supports_requested_information": "yes" if passage["passage_id"] == "p7" else "no",
            "judge": "test-reference",
        } for passage in self.passages]

    def test_precision_pads_missing_slots_and_mrr_uses_full_depth(self):
        labels = evaluation.validate_inputs(self.questions, self.judgments, self.passages)
        short = evaluation.score_ranking("q1", [self.passages[-1]], labels)
        self.assertEqual(short["p_at_5"], 0.2)
        self.assertEqual(short["reciprocal_rank"], 1.0)
        self.assertEqual(short["hit_at_5"], 1)
        self.assertEqual(short["oracle_p_at_5"], 0.2)
        full = evaluation.score_ranking("q1", self.passages, labels)
        self.assertEqual(full["p_at_5"], 0.0)
        self.assertEqual(full["reciprocal_rank"], 1 / 7)
        self.assertEqual(full["first_relevant_rank"], 7)
        self.assertEqual(full["hit_at_5"], 0)
        self.assertEqual(full["oracle_p_at_5"], 0.2)

    def test_no_returned_relevant_result_scores_zero(self):
        labels = evaluation.validate_inputs(self.questions, self.judgments, self.passages)
        for ranking in ([], self.passages[:-1]):
            with self.subTest(ranking=ranking):
                result = evaluation.score_ranking("q1", ranking, labels)
                self.assertEqual(result["p_at_5"], 0.0)
                self.assertEqual(result["reciprocal_rank"], 0.0)

    def test_missing_judgments_are_not_treated_as_nonrelevant(self):
        with self.assertRaisesRegex(ValueError, "Missing judgments"):
            evaluation.validate_inputs(self.questions, self.judgments[:-2] + self.judgments[-1:], self.passages)

    def test_duplicate_and_unknown_ids_are_rejected(self):
        cases = [
            (self.questions * 2, self.judgments, self.passages, "query_id"),
            (self.questions, self.judgments * 2, self.passages, "Duplicate judgment"),
            (self.questions, self.judgments, self.passages * 2, "passage_id"),
            (self.questions, self.judgments + [dict(self.judgments[0], passage_id="unknown")], self.passages, "Unknown"),
            (self.questions, self.judgments + [dict(self.judgments[0], query_id="unknown")], self.passages, "Unknown"),
        ]
        for questions, judgments, passages, message in cases:
            with self.subTest(message=message):
                with self.assertRaisesRegex(ValueError, message):
                    evaluation.validate_inputs(questions, judgments, passages)

    def test_invalid_labels_or_context_are_rejected(self):
        for field, value, message in [
            ("relevance", "", "Relevance"),
            ("relevance", "2", "Relevance"),
            ("supports_requested_information", "maybe", "Support"),
            ("judge", "", "provenance"),
        ]:
            with self.subTest(field=field, value=value):
                rows = [dict(self.judgments[0], **{field: value})] + self.judgments[1:]
                with self.assertRaisesRegex(ValueError, message):
                    evaluation.validate_inputs(self.questions, rows, self.passages)
        with self.assertRaisesRegex(ValueError, "context"):
            evaluation.validate_inputs([dict(self.questions[0], catalog_year="2020")], self.judgments, self.passages)

    def test_ranking_order_does_not_create_relevance_labels(self):
        labels = evaluation.validate_inputs(self.questions, self.judgments, self.passages)
        first = evaluation.score_ranking("q1", self.passages, labels)
        reversed_order = evaluation.score_ranking("q1", list(reversed(self.passages)), labels)
        self.assertEqual(first["reciprocal_rank"], 1 / 7)
        self.assertEqual(reversed_order["reciprocal_rank"], 1)
        self.assertEqual(labels[("q1", "p7")]["relevance"], "1")
        self.assertEqual(labels[("q1", "p1")]["relevance"], "0")
        with self.assertRaisesRegex(ValueError, "Duplicate result"):
            evaluation.score_ranking("q1", [self.passages[0], self.passages[0]], labels)

    def test_synthetic_end_to_end_run_writes_reproducibility_artifacts(self):
        # This fixture never reads the project's evaluation questions or labels.
        with TemporaryDirectory() as directory:
            directory = Path(directory)
            documents = [{
                "document_id": f"doc{i}", "title": f"Synthetic document {i}",
                "text": text, "source_url": "https://catalog.illinois.edu/",
                "degree_program": "CS BS", "catalog_year": "2026-2027",
            } for i, text in enumerate(("alpha beta", "gamma delta"), 1)]
            corpus = directory / "corpus.json"
            corpus.write_text(json.dumps(documents), encoding="utf-8")
            questions = directory / "questions.csv"
            evaluation.write_csv(questions, list(self.questions[0]), [dict(self.questions[0], question="alpha")])
            judgments = directory / "judgments.csv"
            fixture_labels = [dict(
                self.judgments[i - 1], passage_id=f"doc{i}-p001",
                relevance="1" if i == 1 else "0",
                supports_requested_information="yes" if i == 1 else "no",
            ) for i in (1, 2)]
            evaluation.write_csv(judgments, list(fixture_labels[0]), fixture_labels)
            rows = evaluation.run(
                corpus, questions, judgments,
                Path(__file__).resolve().parents[1] / "evaluation/settings.json", directory,
            )
            self.assertEqual([row["system"] for row in rows], ["tfidf", "bm25"])
            for row in rows:
                self.assertEqual(row["p_at_5"], 0.2)
                self.assertEqual(row["mrr"], 1.0)
            manifest = json.loads((directory / "manifest.json").read_text())
            self.assertEqual(manifest["passage_count"], 2)
            self.assertEqual(manifest["judgment_count"], 2)
            self.assertEqual(manifest["file_sha256"][evaluation.display_path(corpus)], evaluation.sha256(corpus))
            for filename in ("results.csv", "per_query.csv", "rankings.csv"):
                self.assertTrue(evaluation.read_csv(directory / filename))


if __name__ == "__main__":
    unittest.main()
